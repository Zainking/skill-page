# Full-pipeline trace — Idea #4: HN silent sanction / evidentiary erasure

> Engineering exemplar run, 2026-12-06. The source idea was REJECTED in the user's
> ToDoList (advisor AS-4: HN/Reddit is moderator discretion, not policy control;
> significance weak). Rendered through the full 6-step pipeline as an engineering
> demonstration only. Step 7 `paper-backup` deliberately SKIPPED. Both stop-points
> (venue / narrative) were pre-authorized by the user. All numbers trace to the
> recorded HN pretests `pretest_hn_*_1201.py` / `pretest_reddit_silent_1201.py`
> and the daily page `daily/2026-12-01.md` page 1.

## Source idea
- ToDoList #4 (2026-12-01): "无声的制裁：HN 隐形封禁的测量与作者留存".
- Status at run time: REJECTED by advisor (AS-4 scenario failure). Produced here only as a pipeline engineering exemplar; the manuscript carries an explicit scope note.

## Step 1 — venue-matcher (投稿匹配)
- Constraints: CCF-C journals only for C-tier; no CCF-C conferences; medical excluded.
- Decision (self-authorized): a measurement/transparency venue (CSCW/CHI class, A/B unrestricted) is the natural home, but the C-tier band is capped to CCF-C journals (HCC/JISA class) under the 2026-11-29 rule. Because the idea is rejected, venue selection is notional — recorded for pipeline completeness only. Manuscript set in the ACM double-column article class as a clean measurement shell.
- Tier verdict: below the B-tier bar on significance — the study measures a phenomenon without attaching a consequence variable (the advisor's exact objection). Impact peak = an auditable evidentiary-erasure measure; no mechanism, no harm estimate.

## Step 2 — narrative-planner (叙事与实验规划)
- Substance check: venue report present → no STOP, but flagged `thin` with a material-expansion manifest (added author panel + cross-platform retention + cohort windows) without fabricating data.
- Candidate narratives: (A) evidentiary erasure / auditability; (B) silent-sanction retention harm; (C) moderation transparency. Card B requires the unobserved notification/event-time data and would overclaim; Card C needs a live consequence variable.
- Decision (self-authorized): **Card A (evidentiary erasure)** — the only narrative whose claim ceiling the current-state snapshot supports. Group/cohort differences are fenced as descriptive, mechanism unresolved.
- Experiment plan: RQ1 prevalence + erasure signature; RQ2 author panel around a dead comment; RQ3 identifiability of transient vs terminal state. Recorded in `references/experiment-plan.md`.

## Step 3 — idea2paper (写成论文)
- Experiments: real HN Firebase v0 API reads (2026-12-01 UTC), seeded uniform sample; figures from saved API responses. Numbers: 1,323 comments, 7.0% dead (CI 5.8–8.5%), text+score erased in 100%, author retained 94.6%, matched panel p=0.20.
- Writing: LaTeX from ACM article class; claim ceiling held throughout ("is consistent with", "measurement of surviving evidence", explicit "null result"); one contribution = evidentiary-erasure measure + boundary result; no fabrication (two uncited closest works handled descriptively; uncited DOI placeholders removed).
- Scope note added in the pdf because the idea is rejected and low-value.
- Compile hygiene: tectonic exit 0; lint applied (no `.bib` note leaks); PDF 12 pages; rendered page visually checked.

## Step 4 — paper-aesthetics (审美优化, intensity 3)
- Fulltext/paragraph/sentence passes against stored rules: claim-strength alignment (CA-0004) on every "sanction"/"harm" phrasing → "dead state"/"evidentiary loss"; abstract tightened; null result stated plainly rather than spun; discussion interprets rather than restates p-values. No new facts.

## Step 5 — scholar-review 1st pass + revision
- Full review, general measurement lens. Deliverable: `verification/review-pass1.md`.
- Major concerns: (i) "sanction" language implies observed intent/harm → replaced with state-marker shorthand + scope note; (ii) cohort difference read as change in moderation practice → fenced as descriptive, mechanism unresolved; (iii) Reddit contrast from 3 raw examples → explicitly bounded as "statement about sources, not platforms". All resolved.

## Step 6 — scholar-review 2nd pass + revision
- Second review: `verification/review-pass2.md`. No P0. Remaining items are disclosed boundaries (current-state snapshot vs transition log, truncated histories, bounded Reddit sample). Silent QA clean. Final recompile exit 0.

## Step 7 — paper-backup: SKIPPED (explicit user instruction).

## Post-delivery revision — reference-lineage strengthening (2026-12-06)
- User feedback: citation count too thin. Revision required before re-upload.
- Every new reference verified against Crossref / publisher DOI. One unverifiable entry (West & Jhaver 2020) was discarded, not invented; two entries with wrong author names were corrected (Jaidka, Mukerjee & Lelkes 2023; Tagharobi & Simbeck 2022).
- `references.bib` expanded 6 → 16 verified entries: moderation explanations (Jhaver et al. 2019 survey, DOI 10.1145/3359294), visibility/shadowban audits (Jaidka et al. 2023 JOC; Yang et al. 2026 CHI; Cotter 2021; Delmonaco et al. 2024), transparency & opacity (Ananny & Crawford 2018; Burrell 2016; Diakopoulos 2016), audit methods (Sandvig et al. 2014), and the platform-moderation monograph (Gillespie 2018).
- In-text citations woven into Introduction, Introduction's visibility paragraph, Related work and Discussion; all claims still bounded to surviving-evidence measurements.
- Recompiled (tectonic, exit 0) and `lint_manuscript.py` now PASSES with 0 blocking defects. PDF: 12 pages.
