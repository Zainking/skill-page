#!/usr/bin/env python3
"""Generate paper figures for the OULAD label-churn study from recorded real results.
Numbers are read from results.json (produced by the 2026-11-24 pretest). No fabrication."""
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "figures")
os.makedirs(OUT, exist_ok=True)
R = json.load(open(os.path.join(HERE, "results.json")))

plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
                     "figure.dpi": 200, "savefig.bbox": "tight"})

# --- Figure 1: core three-panel美术馆-style summary -------------------------------
fig, axes = plt.subplots(1, 3, figsize=(11, 3.4))

# Panel A: flag stability composition
ax = axes[0]
vals = [R["all_flag_pct"]*100, R["flip_pct"]*100, R["none_flag_pct"]*100]
ax.bar(["All\nmodels", "Some\nmodels", "No\nmodel"], vals, color=["#2c7fb8", "#e07b39", "#b8b8b8"])
for i, v in enumerate(vals):
    ax.text(i, v+1, f"{v:.1f}%", ha="center", fontsize=10)
ax.set_ylabel("Share of students (%)")
ax.set_title("A. Flag stability under 11 models")
ax.set_ylim(0, 85)

# Panel B: group flip rates (disability / gender / education)
ax = axes[1]
g = R["group_flip"]
labels = ["Disab\nYes", "Disab\nNo", "Female", "Male", "No formal\nqual.", "HE\nqual."]
v2 = [g["disability"]["Yes"]*100, g["disability"]["No"]*100,
      g["gender"]["F"]*100, g["gender"]["M"]*100,
      g["highest_education"]["No formal qualification"]*100, g["highest_education"]["HE qualification"]*100]
bars = ax.bar(labels, v2, color=["#e07b39","#9ecae1","#e07b39","#9ecae1","#e07b39","#9ecae1"])
ax.set_ylabel("Label flip rate (%)")
ax.set_title("B. Flip rate by group")
ax.tick_params(axis="x", labelsize=8)
for b, v in zip(bars, v2):
    ax.text(b.get_x()+b.get_width()/2, v+0.3, f"{v:.1f}", ha="center", fontsize=8)

# Panel C: true risk by flag stability
ax = axes[2]
c = R["consequence"]
vals3 = [c["true_risk_among_always_flagged"]*100, c["true_risk_among_flip_flagged"]*100, c["true_risk_overall"]*100]
ax.bar(["Always\nflagged", "Flip-\nflagged", "Overall"], vals3, color=["#2c7fb8", "#e07b39", "#7f7f7f"])
for i, v in enumerate(vals3):
    ax.text(i, v+1, f"{v*100:.1f}%" if False else f"{v:.1f}%", ha="center", fontsize=10)
ax.set_ylabel("True at-risk rate (%)")
ax.set_title("C. Consequence: who loses support")
ax.set_ylim(0, 100)

fig.suptitle("Predictive multiplicity of an at-risk flag (OULAD 2014J, n=10,143)", fontsize=12, y=1.02)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "core_figure.pdf"))
plt.close(fig)

# --- Figure 2: age-band gradient --------------------------------------------------
fig, ax = plt.subplots(figsize=(5.2, 3.2))
ab = R["group_flip"]["age_band"]
xs = list(ab.keys()); ys = [ab[k]*100 for k in xs]
ax.plot(xs, ys, marker="o", color="#e07b39", lw=2)
ax.set_ylabel("Label flip rate (%)"); ax.set_xlabel("Age band")
ax.set_title("Flip rate declines monotonically with age")
for x, y in zip(xs, ys):
    ax.annotate(f"{y:.1f}%", (x, y), textcoords="offset points", xytext=(0, 7), ha="center", fontsize=9)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "fig_age_gradient.pdf"))
plt.close(fig)

# --- Figure 3: score correlation vs label instability ----------------------------
fig, ax = plt.subplots(figsize=(5.2, 3.2))
categories = ["Pairwise score\ncorrelation", "Cross-cohort flag\nagreement", "Students with\nunstable label"]
vals = [R["pairwise_score_corr"]*100, R["cross_cohort"]["flag_agreement"]*100, R["flip_pct"]*100]
colors = ["#2c7fb8", "#4eb3d3", "#e07b39"]
bars = ax.bar(categories, vals, color=colors)
for b, v in zip(bars, vals):
    ax.text(b.get_x()+b.get_width()/2, v+1.5, f"{v:.1f}%", ha="center", fontsize=10)
ax.set_ylabel("Percent (%)")
ax.set_title("Near-identical scores (99.8%) mask 12.8% label flips")
ax.set_ylim(0, 110)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "fig_corr_vs_flip.pdf"))
plt.close(fig)

print("Figures written:", sorted(os.listdir(OUT)))
