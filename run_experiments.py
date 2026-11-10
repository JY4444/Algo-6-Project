import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from tsp_combined import compare_algorithms, get_total_distance


# test 10, 25, and 50 cities
# both algorithms use the same cities

def main():
    sizes = [10, 25, 50]
    results = []
    output = Path(__file__).resolve().parent / "results"
    output.mkdir(exist_ok=True)

    for size in sizes:
        ga_route, nn_route, ga_time, nn_time = compare_algorithms(size, False)
        results.append({
            "cities": size,
            "ga_distance": get_total_distance(ga_route),
            "nn_distance": get_total_distance(nn_route),
            "ga_seconds": ga_time,
            "nn_seconds": nn_time
        })

    # save the results for the slides
    with (output / "results.csv").open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(results[0]))
        writer.writeheader()
        writer.writerows(results)

    # use separate scales so both timings are readable
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    for ax, name, key in zip(axes, ["Genetic Algorithm", "Nearest Neighbor"],
                              ["ga_seconds", "nn_seconds"]):
        times = [row[key] * 1000 for row in results]
        ax.plot(sizes, times, marker="o")
        ax.set_title(name)
        ax.set_xlabel("Number of cities")
        ax.set_ylabel("Runtime (milliseconds)")
        ax.set_xticks(sizes)
        ax.grid(alpha=0.3)
    fig.suptitle("Actual runtime: one run per size, different y-axis scales")
    fig.tight_layout()
    fig.savefig(output / "runtime.png", dpi=180)
    plt.close(fig)

    # show theoretical growth, not actual runtime
    # both are O(n^2) when P and G stay fixed
    n_values = list(range(10, 501, 10))
    growth = [(n / 10) ** 2 for n in n_values]
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(n_values, growth, linewidth=3, label="GA: O(n²), fixed P and G")
    ax.plot(n_values, growth, "--", label="Nearest neighbor: O(n²)")
    ax.set_title("Theoretical growth: both curves overlap")
    ax.set_xlabel("Number of cities")
    ax.set_ylabel("Relative growth (n=10 is 1)")
    ax.grid(alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(output / "theoretical_growth.png", dpi=180)
    plt.close(fig)
    print("Saved results.csv and the two graphs to", output)


if __name__ == "__main__":
    main()
