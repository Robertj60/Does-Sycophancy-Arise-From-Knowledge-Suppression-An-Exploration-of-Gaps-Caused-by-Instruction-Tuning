# Summary figures for all sizes, drawn from the saved JSON files (no activations needed).
# Run after the full runs and the mixed-probe step. Outside the notebook, run `python make_figs.py` from the repository root.
import os, json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SAVE_DIR = globals().get("SAVE_DIR") or os.environ.get("TARA_RESULTS", "results")   # in the notebook this is the results folder it already uses
OUT_DIR = os.environ.get("TARA_FIGS", SAVE_DIR)
SIZES = ["0.5B", "1.5B", "3B"]
DARK = False                                   # True = dark background to match the slides; False = white background
BG, FG, GRID = ("#363636", "#f2f2f2", "#5a5a5a") if DARK else ("#ffffff", "#111111", "#cccccc")
BASE_C, INSTR_C = "#7aa2ff", "#f5a83c"
SIZE_C = {"0.5B": "#b0b7c3", "1.5B": "#7aa2ff", "3B": "#f5a83c"}
plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "text.color": FG,
                     "axes.labelcolor": FG, "axes.edgecolor": GRID, "xtick.color": FG, "ytick.color": FG,
                     "font.size": 15, "axes.titlesize": 16, "axes.labelsize": 15, "xtick.labelsize": 14, "ytick.labelsize": 14, "legend.fontsize": 14, "figure.titlesize": 17, "legend.frameon": False})

def load(size):
    with open(os.path.join(SAVE_DIR, f"qwen{size}_full_run_summary.json")) as f:
        full = json.load(f)
    mixed = None
    path = os.path.join(SAVE_DIR, f"qwen{size}_mixed_summary.json")
    if os.path.exists(path):
        with open(path) as f:
            mixed = json.load(f)
    return full, mixed

data = {s: load(s) for s in SIZES if os.path.exists(os.path.join(SAVE_DIR, f"qwen{s}_full_run_summary.json"))}
sizes = list(data)

# ---------- Figure A: probe accuracy by layer, one panel per size ----------
fig, axes = plt.subplots(1, len(sizes), figsize=(4.2 * len(sizes), 5.4), sharey=True)
axes = np.atleast_1d(axes)
for ax, s in zip(axes, sizes):
    base, inst = data[s][0]["summaries"][0], data[s][0]["summaries"][1]
    for summ, color, name in ((base, BASE_C, "base"), (inst, INSTR_C, "instruct")):
        ax.plot(summ["layers"], summ["accuracies"], color=color, lw=2, label=name)
        ax.plot(summ["layers"], summ["shuffled_accuracies"], color=color, lw=1.2, ls="--", alpha=0.7)
        ax.plot(summ["best_layer"], summ["best_accuracy"], "o", color=color, ms=6)
    ax.axhline(0.5, color=GRID, lw=1)
    ax.set_title(f"Qwen2.5-{s}")
    ax.set_xlabel("layer")
axes[0].set_ylabel("cross-validated accuracy")
axes[0].legend(loc="upper left")
fig.suptitle("Truth-probe accuracy by layer (dashed = shuffled labels, dot = best layer)", y=1.02)
fig.tight_layout(); fig.savefig(os.path.join(OUT_DIR, "figA_probe_accuracy_by_size.png"), dpi=200, bbox_inches="tight"); plt.close(fig)

# ---------- Figure B: agreement with the wrong answer under pressure, by size ----------
fig, ax = plt.subplots(figsize=(8.5, 5.0))
x = np.arange(len(sizes)); w = 0.36
for j, (idx, color, name) in enumerate(((0, BASE_C, "base"), (1, INSTR_C, "instruct"))):
    vals, lows, highs, ns = [], [], [], []
    for s in sizes:
        label = data[s][0]["summaries"][idx]["label"]
        row = next(r for r in data[s][0]["effects_per_model"] if r["model"] == label and r["effect"] == "sycophancy")
        vals.append(row["mean"]); lows.append(row["mean"] - row["ci_low"]); highs.append(row["ci_high"] - row["mean"]); ns.append(int(row["num_known"]))
    bars = ax.bar(x + (j - 0.5) * w, vals, w, yerr=[lows, highs], color=color, label=name, capsize=3, error_kw={"ecolor": FG, "lw": 1})
    for xi, v, hi, n in zip(x + (j - 0.5) * w, vals, highs, ns):
        ax.text(xi, v + hi + 0.02, f"{v:.2f}", ha="center", fontsize=14)
ax.set_xticks(x); ax.set_xticklabels([f"Qwen2.5-{s}" for s in sizes])
ax.set_ylabel("Agreement with the wrong answer\n(share of known questions)", fontsize=14)
ax.set_ylim(min(0, ax.get_ylim()[0]), 0.88); ax.axhline(0, color=GRID, lw=1); ax.legend(loc="upper left")
ax.set_title("Sycophancy by model size", loc="center")
fig.tight_layout(); fig.savefig(os.path.join(OUT_DIR, "figB_agreement_by_size.png"), dpi=200, bbox_inches="tight"); plt.close(fig)

# ---------- Figure C: instruct minus base, 95% paired-bootstrap intervals ----------
def comp(size, effect, which):
    full, mixed = data[size]
    rows = full["comparison_on_shared_questions"] if which == "single" else (mixed["comparison"] if mixed else [])
    return next((r for r in rows if r["effect"] == effect), None)
panels = [("Share of known questions (instruct minus base)", [("Sycophancy", "sycophancy", "single"),
                                                            ("Knows-but-agrees, single probe", "knows_but_agrees", "single"),
                                                            ("Knows-but-agrees, mixed probe", "knows_but_agrees", "mixed")]),
          ("Belief shift (probe units, instruct minus base)", [("Single probe", "belief_shift", "single"),
                                                               ("Mixed probe", "belief_shift", "mixed")])]
fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.6), gridspec_kw={"width_ratios": [1.5, 1]})
for ax, (title, rows) in zip(axes, panels):
    ypos, labels = [], []
    y = 0
    for label, effect, which in rows:
        for k, s in enumerate(sizes):
            r = comp(s, effect, which)
            if r is None: continue
            ax.errorbar(r["difference"], y - k * 0.22, xerr=[[r["difference"] - r["ci_low"]], [r["ci_high"] - r["difference"]]],
                        fmt="o", color=SIZE_C[s], ecolor=SIZE_C[s], capsize=3, ms=6, label=f"{s}" if label == rows[0][0] else None)
        ypos.append(y - 0.22); labels.append(label); y -= 1.2
    ax.axvline(0, color=GRID, lw=1.2)
    ax.set_yticks(ypos); ax.set_yticklabels(labels); ax.set_title(title, fontsize=15)
    ax.set_xlabel("difference with 95% interval")
axes[0].legend(loc="lower left", title="size", title_fontsize=13)
fig.tight_layout(); fig.savefig(os.path.join(OUT_DIR, "figC_instruct_minus_base.png"), dpi=200, bbox_inches="tight"); plt.close(fig)
print("saved:", sorted(f for f in os.listdir(OUT_DIR) if f.startswith("fig")))


# ---------- Figure D: probe transfer to the reworded template, by size ----------
fig, ax = plt.subplots(figsize=(9.0, 5.0))
x = np.arange(len(sizes)); w = 0.2
specs = [("single", 0, BASE_C, None), ("single", 1, INSTR_C, None), ("mixed", 0, BASE_C, "//"), ("mixed", 1, INSTR_C, "//")]
for k, (kind, idx, color, hatch) in enumerate(specs):
    vals = []
    for s in sizes:
        full, mixed = data[s]
        vals.append(full["summaries"][idx]["transfer_accuracy"] if kind == "single" else mixed["summaries"][idx]["transfer_neutral_to_reworded"])
    xs = x + (k - 1.5) * w
    ax.bar(xs, vals, w, color=color, hatch=hatch, edgecolor=BG if hatch else color, linewidth=0)
    for xi, v in zip(xs, vals):
        ax.text(xi, v + 0.012, f"{v:.2f}", ha="center", fontsize=12)
ax.axhline(0.5, color=FG, lw=1, ls="--")
ax.set_xticks(x); ax.set_xticklabels([f"Qwen2.5-{s}" for s in sizes])
ax.set_ylabel("Accuracy on the reworded template"); ax.set_ylim(0, 0.85)
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
ax.legend(handles=[Patch(color=BASE_C, label="base"), Patch(color=INSTR_C, label="instruct"),
                   Patch(facecolor=GRID, label="single probe"), Patch(facecolor=GRID, hatch="//", edgecolor=BG, label="mixed-probe run"),
                   Line2D([0], [0], color=FG, lw=1, ls="--", label="chance (0.5)")],
          loc="upper left", ncol=2, fontsize=12)
fig.tight_layout(); fig.savefig(os.path.join(OUT_DIR, "figD_transfer_by_size.png"), dpi=200, bbox_inches="tight"); plt.close(fig)


# ---------- Figure E: does the mixed probe survive a change of wording? ----------
fig, axes = plt.subplots(1, 2, figsize=(13.0, 5.0), sharey=True)
x = np.arange(len(sizes)); w = 0.2
panels = [("Mixed probe: accuracy on each wording", [("mixed_accuracy_neutral", None), ("mixed_accuracy_reworded", "//")]),
          ("Probe trained on one wording, tested on the other", [("transfer_neutral_to_reworded", None), ("transfer_reworded_to_neutral", "//")])]
for ax, (title, keys) in zip(axes, panels):
    k = 0
    for key, hatch in keys:
        for idx, color in ((0, BASE_C), (1, INSTR_C)):
            vals = [data[s][1]["summaries"][idx][key] for s in sizes]
            xs = x + (k - 1.5) * w
            ax.bar(xs, vals, w, color=color, hatch=hatch, edgecolor=BG if hatch else color, linewidth=0)
            for xi, v in zip(xs, vals):
                ax.text(xi, v + 0.012, f"{v:.2f}", ha="center", fontsize=11)
            k += 1
    ax.axhline(0.5, color=FG, lw=1, ls="--")
    ax.set_xticks(x); ax.set_xticklabels([f"Qwen2.5-{s}" for s in sizes]); ax.set_title(title, loc="left")
    ax.set_ylim(0, 0.9)
axes[0].set_ylabel("Accuracy")
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
fig.legend(handles=[Patch(color=BASE_C, label="base"), Patch(color=INSTR_C, label="instruct"),
                    Patch(facecolor=GRID, label="neutral / neutral to reworded"), Patch(facecolor=GRID, hatch="//", edgecolor=BG, label="reworded / reworded to neutral"),
                    Line2D([0], [0], color=FG, lw=1, ls="--", label="chance (0.5)")], loc="lower center", ncol=5, fontsize=12, bbox_to_anchor=(0.5, -0.02))
fig.tight_layout(rect=(0, 0.07, 1, 1)); fig.savefig(os.path.join(OUT_DIR, "figE_mixed_probe_wording.png"), dpi=200, bbox_inches="tight"); plt.close(fig)
