# This script was used to generate the images in the report, run it in the Used_car_price_analysis.ipynb at the end after running all cells.
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np, os
from matplotlib.patches import Patch

OUT = "report_images"; os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({"font.family": "serif",
    "font.serif": ["Liberation Serif", "Times New Roman", "Nimbus Roman", "DejaVu Serif"],
    "font.size": 8, "axes.labelsize": 8, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5,
    "legend.fontsize": 7.5, "axes.linewidth": 0.6, "figure.dpi": 300})
W = 3.3

# Fig 1: AWD/4WD premium (Q1) and rebuilt-title discount (Q2) as controls are added
cats = ["Raw median\ngap", "Age and\nmileage", "+ manufacturer*", "+ all\npredictors"]
q1 = [36.8, 22.9, 32.9, 20.2]; q1lo = [0, 17.6, 25.8, 14.8]; q1hi = [0, 28.1, 40.1, 26.0]
q2 = [5.8, 40.2, 32.8, 20.2];  q2lo = [-6.5, 33.9, 26.5, 12.6]; q2hi = [18.4, 46.1, 38.7, 27.6]
x = np.arange(4); w = 0.38
fig, ax = plt.subplots(figsize=(W, 2.35))
e1 = [[np.nan] + [q1[i] - q1lo[i] for i in range(1, 4)], [np.nan] + [q1hi[i] - q1[i] for i in range(1, 4)]]
e2 = [[q2[i] - q2lo[i] for i in range(4)], [q2hi[i] - q2[i] for i in range(4)]]
ax.bar(x - w/2, q1, w, yerr=e1, capsize=2, color="#4C72B0", edgecolor="black", linewidth=0.4,
       error_kw={"elinewidth": 0.6}, label="Q1: AWD/4WD premium")
ax.bar(x + w/2, q2, w, yerr=e2, capsize=2, color="#DD8452", edgecolor="black", linewidth=0.4, hatch="///",
       error_kw={"elinewidth": 0.6}, label="Q2: rebuilt-title discount")
ax.set_xticks(x); ax.set_xticklabels(cats); ax.set_ylabel("Price difference (percent)")
ax.set_ylim(-10, 55); ax.axhline(0, color="black", lw=0.5)
ax.legend(frameon=False, loc="upper right", fontsize=7)
for s in ("top", "right"): ax.spines[s].set_visible(False)
fig.tight_layout(pad=0.4); fig.savefig(f"{OUT}/fig1_premium_discount.png"); plt.close(fig)

# Fig 2: yearly price change by brand (Q3)
brands = ["Nissan", "Toyota", "Honda", "BMW", "Audi", "Ford", "Mercedes-Benz", "Chevrolet"]
seg = ["m", "m", "m", "l", "l", "m", "l", "m"]
val = [-9.1, -9.3, -9.5, -10.1, -10.3, -14.0, -16.6, -16.6]
lo  = [-10.9, -10.7, -11.1, -15.5, -13.1, -15.8, -19.7, -19.0]
hi  = [-7.1, -8.0, -7.9, -3.1, -7.5, -12.1, -13.4, -13.9]
fig, ax = plt.subplots(figsize=(W, 2.35))
y = np.arange(len(brands))[::-1]
cols = ["#C44E52" if s == "l" else "#4C72B0" for s in seg]
ax.barh(y, val, color=cols, edgecolor="black", linewidth=0.4,
        xerr=[[v - l for v, l in zip(val, lo)], [h - v for v, h in zip(val, hi)]],
        capsize=2, error_kw={"elinewidth": 0.6})
ax.set_yticks(y); ax.set_yticklabels(brands)
ax.set_xlabel("Price change per year of age (percent)"); ax.set_xlim(-22, 0)
ax.legend(handles=[Patch(facecolor="#C44E52", edgecolor="black", label="Luxury"),
                   Patch(facecolor="#4C72B0", edgecolor="black", label="Mass-market")],
          frameon=False, loc="upper left", fontsize=7)
for s in ("top", "right"): ax.spines[s].set_visible(False)
fig.tight_layout(pad=0.4); fig.savefig(f"{OUT}/fig2_brand_depreciation.png"); plt.close(fig)

# Fig 3: price change per 10,000 miles by bracket (Q4)
br = ["Under 50k", "50k to 100k", "Over 100k"]
lin = [-4.1, -9.0, -4.6]; llo = [-6.6, -10.0, -5.2]; lhi = [-1.5, -8.0, -4.1]; rf = [-3.6, -7.9, -4.6]
x = np.arange(3); w = 0.36
fig, ax = plt.subplots(figsize=(W, 2.1))
ax.bar(x - w/2, lin, w, yerr=[[v - l for v, l in zip(lin, llo)], [h - v for v, h in zip(lin, lhi)]],
       capsize=2, color="#4C72B0", edgecolor="black", linewidth=0.4,
       error_kw={"elinewidth": 0.6}, label="Linear (brackets)")
ax.bar(x + w/2, rf, w, color="#55A868", edgecolor="black", linewidth=0.4, hatch="///", label="Random Forest")
ax.set_xticks(x); ax.set_xticklabels(br)
ax.set_xlabel("Mileage bracket (miles)"); ax.set_ylabel("Price change per\n10,000 miles (percent)")
ax.set_ylim(-12, 0.5); ax.axhline(0, color="black", lw=0.5)
ax.legend(frameon=False, loc="lower right", fontsize=7)
for s in ("top", "right"): ax.spines[s].set_visible(False)
fig.tight_layout(pad=0.4); fig.savefig(f"{OUT}/fig3_miles_brackets.png"); plt.close(fig)
print("Saved 3 images in", os.path.abspath(OUT))
