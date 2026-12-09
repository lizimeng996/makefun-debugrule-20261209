# Debugging rule candidates

Scores are ordered as **subject / specific trap / concrete move / crispness / leverage**, each out of 5. Character counts include spaces and punctuation in the candidate sentence.

1. **Silent pipeline failure** — 151 characters
   > When a shell pipeline reports success despite a failed step, enable `set -o pipefail`, rerun it, and check the status before trusting the last command.

   Trap: a pipeline hides an earlier failure; move: enable `pipefail` and inspect the status. **Score: 5 / 5 / 5 / 4 / 5.**

2. **Unreproduced flaky state** — 132 characters
   > When a randomized test flakes, save the failing seed and generated input before retrying, then replay that input with the same seed.

   Trap: a flaky failure disappears on retry; move: save the seed and input, then replay. **Score: 5 / 5 / 5 / 5 / 4.**

3. **Unchecked assumption** — 133 characters
   > When a suspected invariant is only an assumption, assert it at the boundary and replay the failing input to find the first violation.

   Trap: an unverified invariant; move: assert it at the boundary and replay. **Score: 5 / 5 / 5 / 4 / 4.**

4. **Environment drift** — 147 characters
   > When code fails on only one machine, diff runtime versions, lockfiles, and effective config, then replay the same input in the failing environment.

   Trap: machines differ silently; move: diff runtime, lockfile, and config, then replay. **Score: 5 / 5 / 5 / 4 / 5.**

5. **Race under load** — 151 characters
   > When load exposes a lost update, pause two workers after reading the same value, release both writes, and assert the final value to reproduce the race.

   Trap: a load-only lost update; move: coordinate two workers and assert the final value. **Score: 5 / 5 / 4 / 4 / 5.**

6. **Stale cache** — 136 characters
   > When a deploy seems to ignore a code change, bypass the cache for the same request and compare responses before purging the suspect key.

   Trap: stale cached output; move: compare a cache bypass with the cached response. **Score: 5 / 5 / 5 / 5 / 4.**

7. **Timezone-dependent dates** — 138 characters
   > When a date changes across time zones, replay the same timestamp in UTC and the failing zone, then compare the instants before formatting.

   Trap: local-time conversion; move: replay UTC and the failing zone and compare instants. **Score: 5 / 5 / 5 / 5 / 4.**

8. **Retry off-by-one** — 147 characters
   > When retries make one request too many, replace the remote call with a counting stub and assert total calls for retry limits of zero, one, and two.

   Trap: an off-by-one retry loop; move: count calls at limits 0, 1, and 2. **Score: 5 / 5 / 5 / 4 / 4.**

9. **Swallowed exceptions** — 135 characters
   > When a caught exception becomes a success response, temporarily re-raise it with its original traceback and replay the failing request.

   Trap: an exception is swallowed into success; move: re-raise with traceback and replay. **Score: 5 / 5 / 5 / 5 / 4.**

10. **Wrong layer blamed** — 131 characters
    > When a UI shows wrong data, replay its exact request directly against the API and compare the raw response with the rendered value.

    Trap: blame lands on the wrong layer; move: compare the direct API bytes with the UI value. **Score: 5 / 5 / 5 / 5 / 5.**

11. **Order-dependent output** — 144 characters
    > When output changes with input order, replay the same records in reversed order and compare results by stable ID to expose the order assumption.

    Trap: hidden input-order dependence; move: reverse the records and compare by stable ID. **Score: 5 / 5 / 5 / 4 / 4.**

12. **Configuration precedence** — 138 characters
    > When an environment variable seems ignored, print the effective value and its source, then unset the higher-priority override and restart.

    Trap: an override masks the intended setting; move: print the source, unset the override, and restart. **Score: 5 / 5 / 5 / 5 / 5.**

13. **Schema drift in old data** — 131 characters
    > When only old records fail, copy one failing record into a test fixture, run the pending migrations, and replay the same operation.

    Trap: old data no longer matches the schema; move: fixture one record, migrate it, and replay. **Score: 5 / 5 / 5 / 5 / 4.**

14. **Resource leak** — 149 characters
    > When a process fails only after many requests, sample its open file count before and after each request, then repeat one request to isolate the leak.

    Trap: a request-driven file-descriptor leak; move: sample counts around one repeated request. **Score: 5 / 5 / 4 / 4 / 4.**

15. **Encoding mismatch** — 144 characters
    > When text corrupts in transit, capture its bytes before and after each decode boundary and locate the first change before altering the encoding.

    Trap: bytes change at an unknown decode boundary; move: capture bytes around each boundary. **Score: 5 / 5 / 4 / 4 / 4.**

16. **Dependency regression** — 143 characters
    > When a dependency update breaks a request, replay the same minimal input with old and new versions while keeping all other dependencies pinned.

    Trap: a dependency version regression; move: run the same reproducer against old and new versions. **Score: 5 / 5 / 5 / 5 / 5.**

17. **Shared test state** — 151 characters
    > When a test passes alone but fails in the suite, shuffle the order and remove preceding tests until the smallest failing sequence reveals leaked state.

    Trap: tests leak shared state; move: shrink the shuffled failing sequence. **Score: 5 / 5 / 4 / 4 / 4.**

18. **False-positive regression test** — 155 characters
    > When a regression test passes after a fix, temporarily revert only the fix and confirm the test fails for the original bug, then restore the fix and rerun.

    Trap: a green regression test may not detect the bug; move: revert only the fix and demand the original failure. **Score: 5 / 5 / 5 / 4 / 5.**

## Winner and polish

Candidate 18 wins because it targets a common, costly trap that can give false confidence in any fix: a regression test that is green even when the bug is present. Removing only the fix checks that the test detects the original failure, then restoring it confirms the repair. Unlike a seed replay or layer comparison, this check validates whether the regression test itself protects future changes.

The final wording was tightened from “When a regression test passes after a fix, temporarily revert only the fix and confirm the test fails for the original bug, then restore the fix and rerun” to **“A passing regression test can miss the bug; temporarily undo only the fix, confirm it fails for the original reason, then restore the fix and rerun.”** The revision removes the time-setting opener, uses shorter verbs, and stays one sentence at 148 characters.
