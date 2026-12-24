import csv
import matplotlib.pyplot as plt

plt.rcParams["font.sans-serif"] = "DejaVu Sans"
plt.rcParams["axes.edgecolor"] = "#333333"
plt.rcParams["axes.linewidth"] = 0.8

rows = []
with open("results.csv", mode="r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for r in reader:
        status = (r.get("Status") or "").strip()
        val = (r.get("Time_Seconds") or "").strip()
        if status == "Completed" and val not in ("", "N/A"):
            rows.append({
                "label": r["Array_Size_Label"].strip(),
                "n": int(r["Array_Size_N"]),
                "algo": r["Algorithm"].strip(),
                "time": float(val),
            })

# 1) Log-scale growth chart (distinct colors & markers)
algos = sorted({r["algo"] for r in rows})
scales = ["10^2", "10^4", "10^6"]
markers = ["o", "s", "^", "D", "v", "P", "X", "*", "<", ">"]
cmap = plt.get_cmap("tab10")

fig, ax = plt.subplots(figsize=(12.5, 6.8))
for idx, algo in enumerate(algos):
    xs, ys = [], []
    for s in scales:
        match = [r["time"] for r in rows if r["algo"] == algo and r["label"] == s]
        if match:
            xs.append(s)
            ys.append(match[0])
    ax.plot(
        xs,
        ys,
        marker=markers[idx % len(markers)],
        color=cmap(idx % 10),
        linewidth=2.2,
        markersize=7,
        label=algo,
    )

ax.set_yscale("log")
ax.grid(True, which="major", linestyle="-", alpha=0.35)
ax.grid(True, which="minor", linestyle=":", alpha=0.2)
ax.set_xlabel("Array Size (n)", fontsize=11.5, fontweight="bold")
ax.set_ylabel("Execution Time (seconds, log scale)", fontsize=11.5, fontweight="bold")
ax.set_title("CMP5701 Sorting Algorithms — Empirical Time Complexity", fontsize=13.5, fontweight="bold", pad=12)
ax.legend(
    title="Algorithms",
    fontsize=9.5,
    title_fontsize=10,
    loc="center left",
    bbox_to_anchor=(1.02, 0.5),
    frameon=True,
    facecolor="#FAFAFA",
    edgecolor="#CCCCCC",
)
fig.text(
    0.01,
    0.01,
    "Note: Recursive Insertion Sort excluded at 10^6 due to recursion stack overflow.",
    fontsize=9,
    style="italic",
    color="#444444",
)
fig.savefig("chart_log_growth.png", dpi=240, bbox_inches="tight")
plt.close(fig)

# 2) Zoomed bar chart for fast algorithms at 10^6
fast_1e6 = [r for r in rows if r["label"] == "10^6" and r["time"] < 100]
fast_1e6.sort(key=lambda r: r["time"])

labels = [r["algo"] for r in fast_1e6]
times = [r["time"] for r in fast_1e6]
fast_colors = ["#2A9D8F", "#264653", "#E9C46A", "#F4A261"]

fig, ax = plt.subplots(figsize=(9.2, 5.4))
bars = ax.bar(labels, times, width=0.52, color=fast_colors[:len(labels)], edgecolor="#222222", linewidth=0.7)
ax.set_ylim(0, max(times) * 1.2)
ax.grid(axis="y", linestyle="--", alpha=0.4)
ax.set_ylabel("Execution Time (seconds)", fontsize=11.5, fontweight="bold")
ax.set_title("10^6 Scale — Fast Algorithms (Merge & Quick Sort)", fontsize=13.5, fontweight="bold", pad=12)
ax.tick_params(axis="x", rotation=15, labelsize=10)
for tick in ax.get_xticklabels():
    tick.set_ha("right")

for bar, t in zip(bars, times):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.05,
        f"{t:.2f}s",
        ha="center",
        va="bottom",
        fontsize=10.5,
        fontweight="bold",
    )

fig.savefig("chart_1e6_fast.png", dpi=240, bbox_inches="tight")
plt.close(fig)

# 3) Slow algorithms at 10^6 (in hours)
slow_1e6 = [r for r in rows if r["label"] == "10^6" and r["time"] >= 100]
slow_1e6.sort(key=lambda r: r["time"])

s_labels = [r["algo"] for r in slow_1e6]
s_hours = [r["time"] / 3600.0 for r in slow_1e6]

fig, ax = plt.subplots(figsize=(9.6, 5.4))
bars = ax.barh(s_labels, s_hours, height=0.55, color="#E76F51", edgecolor="#222222", linewidth=0.7)
ax.set_xlim(0, max(s_hours) * 1.2)
ax.grid(axis="x", linestyle="--", alpha=0.4)
ax.set_xlabel("Execution Time (hours)", fontsize=11.5, fontweight="bold")
ax.set_title("10^6 Scale — O(n^2) Algorithms Compute Cost", fontsize=13.5, fontweight="bold", pad=12)
ax.tick_params(axis="y", labelsize=10)

for bar, h in zip(bars, s_hours):
    ax.text(
        bar.get_width() + 0.35,
        bar.get_y() + bar.get_height() / 2,
        f"{h:.2f}h",
        va="center",
        ha="left",
        fontsize=10.5,
        fontweight="bold",
    )

fig.savefig("chart_1e6_slow_hours.png", dpi=240, bbox_inches="tight")
plt.close(fig)

print("Generated all 3 polished charts!")