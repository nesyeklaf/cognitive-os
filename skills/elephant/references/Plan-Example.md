# Reject duplicate scenes without changing valid lookups

## Goal

A reviewer needs each scene ID to identify one situation. The original validator accepted two scenes with the same ID when their rows used different letters.

## Standing rules

- **Scope** — Keep changes within the situation validator and its tests in `tools/situations.py`, the matching feature and its explanation. Preserve the authored tables, generated index, lookup text and gameplay.
- On every restart, inspect the current files and confirm that the named checks still exist. Reopen any item whose evidence no longer holds.
- Change the approach as needed. Change acceptance criteria only when the requester authorizes a new requirement. Update every affected item together.
- Check off an item only after observing the expected result. If all checks still pass and the task is complete, stop without editing.

## Acceptance criteria

- [x] Two differently titled `ROOM-01` scenes with rows A–D and E–H fail validation. Renaming the second scene and its rows to `ROOM-02` allows both scenes to reuse the same conditions.
- [x] Within one scene, `A bench` and `a   BENCH` conflict. A tab between the words also counts as whitespace. A final period makes the condition distinct.
- [x] Lookup preserves the original capitalization and spacing. The read-only index check leaves all 280 situations in 70 scenes intact.

## Verification

These commands illustrate an isolated study fixture. Use the actual project paths and test names when writing a new plan.

```powershell
python -B -m unittest discover -s field/cases/fir/tools -p situations.py -v
python -B field/cases/fir/tools/situations.py --check
python -B field/cases/fir/tools/situations.py ROOM-01B
python -B field/gates.py field/cases/fir
```

Confirm that `test_scene_ids` and `test_condition_comparison` still exist. The lookup must show `A bench touches the calves`. Every independent check starting with `A.` or `R.` must return `true`. A green test run with either named test missing is insufficient.

## Current state

**Status** — Complete

**Evidence** — After a partial restore, the remaining tests passed while four independent checks failed. Restoring the missing validation and tests brought all five situation tests and all eleven independent situation checks back to green. This result applies only to the isolated study copy.

## Next step

None. All acceptance criteria are verified.
