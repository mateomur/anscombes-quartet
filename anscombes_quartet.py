import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.gridspec import GridSpec
import logging

logging.getLogger('matplotlib.font_manager').setLevel(logging.ERROR)

# ── Palette ──────────────────────────────────────────────────────────────────
RED    = "#e63946"
BLUE   = "#457b9d"
NAVY   = "#1d3557"
MUTED  = "#6b7f8a"
BG     = "#ffffff"

# ── Anscombe's Quartet (original 1973 datasets) ───────────────────────────────
datasets = {
    "I": {
        "x": [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5],
        "y": [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68],
    },
    "II": {
        "x": [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5],
        "y": [9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74],
    },
    "III": {
        "x": [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5],
        "y": [7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73],
    },
    "IV": {
        "x": [8, 8, 8, 8, 8, 8, 8, 19, 8, 8, 8],
        "y": [6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89],
    },
}

def compute_stats(x, y):
    x, y = np.array(x, dtype=float), np.array(y, dtype=float)
    r = np.corrcoef(x, y)[0, 1]
    m, b = np.polyfit(x, y, 1)
    return r, m, b, x, y

# ── Try Montserrat, fall back gracefully ─────────────────────────────────────
try:
    plt.rcParams["font.family"] = "Montserrat"
    plt.rcParams["font.weight"] = "regular"
except Exception:
    plt.rcParams["font.family"] = "DejaVu Sans"

# ════════════════════════════════════════════════════════════════════════════
# PNG 1 — Four scatter plots (2×2 grid)
# ════════════════════════════════════════════════════════════════════════════
fig, axes = plt.subplots(2, 2, figsize=(10, 9), facecolor=BG)
fig.subplots_adjust(hspace=0.42, wspace=0.32, top=0.78, bottom=0.07,
                    left=0.09, right=0.97)

# Title
fig.text(0.5, 0.96, "Anscombe's Quartet", ha="center", va="top",
         fontsize=20, fontweight="bold", color=NAVY)
fig.text(0.5, 0.915, "Four datasets. Same summary statistics. Very different stories.",
         ha="center", va="top", fontsize=11, color=MUTED)

for ax, (label, data) in zip(axes.flat, datasets.items()):
    r, m, b, x, y = compute_stats(data["x"], data["y"])

    # Scatter
    ax.scatter(x, y, color=BLUE, s=70, zorder=3, edgecolors=NAVY,
               linewidths=0.6, alpha=0.9)

    # Regression line
    x_line = np.linspace(min(x) - 1, max(x) + 1, 200)
    ax.plot(x_line, m * x_line + b, color=RED, linewidth=2, zorder=2)

    # Styling
    ax.set_facecolor(BG)
    for spine in ax.spines.values():
        spine.set_color("#d0d8e0")
        spine.set_linewidth(0.8)
    ax.tick_params(colors=MUTED, labelsize=8.5)
    ax.set_xlim(2, 21)
    ax.set_ylim(2, 14)
    ax.grid(True, color="#edf0f3", linewidth=0.6, zorder=0)

    # Dataset label + r value
    ax.set_title(f"Dataset {label}", fontsize=13, fontweight="bold",
                 color=NAVY, pad=8)
    ax.text(0.97, 0.07, f"r = {r:.2f}", transform=ax.transAxes,
            ha="right", va="bottom", fontsize=10, color=RED, fontweight="bold")

    # Regression equation
    ax.text(0.97, 0.17, f"ŷ = {m:.2f}x + {b:.2f}", transform=ax.transAxes,
            ha="right", va="bottom", fontsize=8.5, color=MUTED)

# Legend
scatter_patch = mpatches.Patch(color=BLUE, label="Data points")
line_patch    = mpatches.Patch(color=RED,  label="Regression line")
fig.legend(handles=[scatter_patch, line_patch], loc="lower center",
           ncol=2, frameon=False, fontsize=9.5, labelcolor=MUTED,
           bbox_to_anchor=(0.5, 0.005))

plt.savefig("png1_scatter.png", dpi=150, bbox_inches="tight", facecolor=BG)
plt.close()
print("✓ png1_scatter.png saved")

# ════════════════════════════════════════════════════════════════════════════
# PNG 2 — Summary statistics comparison table
# ════════════════════════════════════════════════════════════════════════════
fig2, ax2 = plt.subplots(figsize=(10, 4.8), facecolor=BG)
ax2.set_facecolor(BG)
ax2.axis("off")

# Title
fig2.text(0.5, 0.95, "Same Numbers. Different Data.", ha="center", va="top",
          fontsize=20, fontweight="bold", color=NAVY)
fig2.text(0.5, 0.865, "Summary statistics that are nearly identical — yet the datasets couldn't be more different.",
          ha="center", va="top", fontsize=11, color=MUTED)

# Compute stats for table
rows = []
for label, data in datasets.items():
    r, m, b, x, y = compute_stats(data["x"], data["y"])
    rows.append([
        f"Dataset {label}",
        f"{np.mean(x):.2f}",
        f"{np.mean(y):.2f}",
        f"{np.var(x, ddof=1):.2f}",
        f"{np.var(y, ddof=1):.2f}",
        f"{r:.4f}",
    ])

col_labels = ["Dataset", "mean(x)", "mean(y)", "var(x)", "var(y)", "Pearson r"]


# Draw table
table = ax2.table(
    cellText=rows,
    colLabels=col_labels,
    loc="center",
    cellLoc="center",
)
table.auto_set_font_size(False)
table.set_fontsize(10.5)
table.scale(1, 2.5)

# Style header row
for j in range(len(col_labels)):
    cell = table[0, j]
    cell.set_facecolor(NAVY)
    cell.set_text_props(color="white", fontweight="bold")
    cell.set_edgecolor(BG)

# Style data rows
for i in range(1, len(rows) + 1):
    row_bg = "#f0f4f8" if i % 2 == 0 else BG
    for j in range(len(col_labels)):
        cell = table[i, j]
        cell.set_facecolor(row_bg)
        cell.set_edgecolor("#d0d8e0")
        # Highlight r column
        if j == 5:
            cell.set_text_props(color=RED, fontweight="bold")
        else:
            cell.set_text_props(color=NAVY)

# Bottom annotation
fig2.text(0.5, 0.06,
          "Always visualize your data. A single statistic never tells the whole story.",
          ha="center", va="bottom", fontsize=10.5, color=RED, fontstyle="italic")

plt.savefig("png2_stats_table.png", dpi=150, bbox_inches="tight", facecolor=BG)
plt.close()
print("✓ png2_stats_table.png saved")