import argparse
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

parser = argparse.ArgumentParser()
parser.add_argument("--output", required=True, type=Path)
parser.add_argument("--style", type=Path)
args = parser.parse_args()

if args.style:
    plt.style.use(args.style)

solutions = ["Maatwerk", "Academy Attendance", "RegisterBlast"]

max_points = 915

lower = [835 / max_points * 100,
         433 / max_points * 100,
         517 / max_points * 100]

upper = [915 / max_points * 100,
         875 / max_points * 100,
         875 / max_points * 100]

uncertainty = [hi - lo for lo, hi in zip(lower, upper)]

fig, ax = plt.subplots(figsize=(8, 3.5), layout="constrained")

color = plt.rcParams["axes.prop_cycle"].by_key()["color"][0]

ax.barh(
    solutions, lower,
    color=color,
    height=0.45,
    label="Ondergrens"
)

ax.barh(
    solutions, uncertainty,
    left=lower,
    color=color,
    alpha=0.30,
    height=0.45,
    label="Aanvullende mogelijke score"
)

for i, (lo, hi) in enumerate(zip(lower, upper)):
    label = f"{lo:.1f}–{hi:.1f}%".replace(".", ",")
    ax.text(hi, i - 0.28, label, ha="right", va="bottom")

ax.set_xlim(0, 100)
ax.set_ylim(-0.65, len(solutions) - 0.5)
ax.invert_yaxis()
ax.xaxis.set_major_formatter(PercentFormatter(100))
ax.set_xlabel("Gewogen MCA-score")
ax.set_axisbelow(True)
ax.grid(axis="x", alpha=0.2)
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.22))

fig.savefig(args.output, dpi=200, bbox_inches="tight")
plt.close(fig)