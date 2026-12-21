# 05 — Submission Readiness

**Verdict: NOT ready for submission. Suitable for supervisor review as a working draft only. Reviewer 4's remaining must-fix items are one mechanism paragraph (answerable with labelled new evidence), a source-availability fix and a LaTeX cleanup; the last two need your files/actions.**

## Counts (from `01_REVIEWER_COMMENT_MATRIX.md`)
| Measure | Number |
|---|---|
| Reviewer comments identified | **31** = round 1: 25 (R1 7, R2 7, R4 11) + round 2: 6 (R1 approval 1; R4 five: 3 must-fix, 2 optional). Round-2 Reviewer 2 raised none. |
| Ready (truthful response can be written now; manuscript edit pending) | **9** |
| Provisionally addressed | **15** |
| Blocked | **7** (R1-C6, R4-C1, R4-C2, R4-C6, R4-C11, R2-R4-M2, R2-R4-M3) |

**Deadline: Dec 30, 2026.** The revised manuscript is still unavailable, so none of the edits has been verified.

## Critical blockers
1. Table 7 / Table 9 ZeroScore discrepancy unresolved (U1); affects R4-C1 and the abstract.
2. Weights used in the reported runs unknown (U3); Eq. 2 may be wrong.
3. Factorial per-seed outputs missing (U5); R4-C2 cannot be backed by verified data.
4. Revised manuscript not supplied (U7); Reviewer 4's reported baselines/statistics unaudited (U11).
5. LaTeX source for artefact cleanup (U8, R2-R4-M3).
6. Source-state/rebuild requirement (R2-R4-M2, U12).

## Manuscript sections needing the most work
Abstract/Highlights/Conclusion (claims reversed by Table 7); Setup & baselines; Scoring equation; Tables 7 and 9; Ablation/factorial interpretation; Reproducibility; Limitations.

## Next actions (priority order)
1. Supply the revised manuscript (PDF + LaTeX) so locations, the baselines Reviewer 4 names and the round-1 changes can be verified. (Decision letter received.)
2. Locate the original run artefacts (per-seed logs, configs, ZeroScore config, workloads, build tree) on the machine that produced Tables 7/9. If found, resolve U1-U3, U5 from data.
3. If they cannot be found, decide with the supervisor between re-running from the verified commit (labelled as a new experiment) and narrowing claims; see `04_UNRESOLVED_EVIDENCE.md`.
4. Rewrite Abstract/Conclusion as a trade-off finding; add the limitations listed in `03`.
5. Re-check every number in the response letter against the final manuscript before sending.
