# Experiment plan v1 — OULAD label churn

E1 (RQ1): 11-model churn baseline on 2014J (n=10,143), top-20% quota. Metrics: pairwise score corr, all/none/some flag shares, mean flags/student. DONE (real).
E2 (RQ2): group flip rates by disability/gender/age/education/imd, descriptive. DONE (real).
E3 (RQ3): cross-cohort retraining 2013J->2014J vs same-cohort; flag agreement + score corr. DONE (real).
E4 (RQ4): consequence = true-risk rate by flag-stability group. DONE (real).
DECISIVE GATE (NOT RUN): distance-to-threshold control |score-20%|; if group differences vanish, the fairness claim collapses to a trivial boundary effect. Reported as open gap; never fabricated.
Load-bearing matrix: E1+E4 carry the core claim; E2 is descriptive secondary; E3 is a robustness mirror. Kill criterion for E2 claim = E2 decisive gate null result.
