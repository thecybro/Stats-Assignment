
# Import the necessary libraries for calculation
"""
    To get the necessary packages used;
    run either `python -m pip install numpy scipy matplotlib`
    or
    `uv add numpy scipy matplotlib`
"""
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import skew, kurtosis


# Latency data we extracted from the csv
latency = [
    24, 31, 72, 45, 27, 96, 35, 52,
    29, 64, 41, 38, 81, 31, 48, 22,
    118, 57, 42, 69, 26, 44, 33, 205
]

# Data about the architectures
architectures = {
    "CNN": [24, 31, 27, 35, 29, 38, 31, 22, 42, 26, 33],
    "Hybrid": [45, 52, 41, 48, 57, 44],
    "Transformer": [72, 96, 64, 81, 118, 69, 205]
}

mean = np.mean(latency)

median = np.median(latency)

# ddof=1 is just to tell NumPy to use n - 1.
sample_sd = np.std(latency, ddof=1)

# We use sorted data for correctness
ordered = sorted(latency)
n = len(ordered)
mid = n // 2 # Floor division; removes the trailing decimal(s)

# Lower half (25%) is for Q1
lower_half = ordered[:mid]

# Lower half (75%) is for Q3
upper_half = ordered[mid:] if n % 2 == 0 else ordered[mid + 1:]

q1 = np.median(lower_half)
q3 = np.median(upper_half)

# bias=True uses the uncorrected population moment coefficient.
gamma1 = skew(latency, bias=True)

# fisher=True subtracts 3.
# bias=True uses the uncorrected moment coefficient.
excess_kurtosis = kurtosis(
    latency,
    fisher=True,
    bias=True
)


# Results we calculated in parts A and C
hand_results = {
    "Mean": 55.4167,
    "Median": 43.0000,
    "Sample SD": 39.9521,
    "Q1": 31.0000,
    "Q3": 66.5000,
    "Skewness (gamma1)": 2.4275,
    "Excess kurtosis": 6.3433
}

software_results = {
    "Mean": mean,
    "Median": median,
    "Sample SD": sample_sd,
    "Q1": q1,
    "Q3": q3,
    "Skewness (gamma1)": gamma1,
    "Excess kurtosis": excess_kurtosis
}

print("\nSOFTWARE VERIFICATION")
print("=" * 72)

print(
    f"{'Statistic':<25}"
    f"{'Hand result':>15}"
    f"{'Software':>15}"
    f"{'Difference':>15}"
)

print("-" * 72)

for name, hand_value in hand_results.items():
    software_value = software_results[name]
    difference = abs(hand_value - software_value)

    print(
        f"{name:<25}"
        f"{hand_value:>15.4f}"
        f"{software_value:>15.4f}"
        f"{difference:>15.4f}"
    )


def calculate_box_stats(values):
    """
    here; we calculate box plot components using the median-of-halves method;
    which just means taking middle value of the lower half(25%) vs upper half (75%)

    Q1 = median of the lower half.
    Median = median of all observations.
    Q3 = median of the upper half.

    IQR = Q3 - Q1

    Lower fence = Q1 - 1.5 * IQR
    Upper fence = Q3 + 1.5 * IQR

    Whiskers just mean the smallest/largest value in the observation

    Observations outside the fences are outliers; so we plot them differently
    """

    # Sorting keeps things correct; and also we aren't losign anythign
    # by sorting, so it's better to keep things sorted
    values = sorted(values)
    n = len(values)
    mid = n // 2 # Floor division removes trailing decimals

    # If we have even number of values; we can cleanly split them into 2
    if n % 2 == 0:
        lower_half = values[:mid] # This just means 0 to mid
        upper_half = values[mid:] # This means mid to end
    else:
        lower_half = values[:mid]
        upper_half = values[mid + 1:]

    q1 = np.median(lower_half)
    med = np.median(values)
    q3 = np.median(upper_half)

    iqr = q3 - q1

    lower_fence = q1 - 1.5 * iqr
    upper_fence = q3 + 1.5 * iqr

    non_outliers = [
        x for x in values
        # The values are not outliers if they lie within 2 fences
        if lower_fence <= x <= upper_fence
    ]

    outliers = [
        x for x in values
        # The values are outliers if they outside of 2 fences
        if x < lower_fence or x > upper_fence
    ]

    return {
        "q1": q1,
        "med": med,
        "q3": q3,
        "whislo": min(non_outliers),
        "whishi": max(non_outliers),
        "fliers": outliers
    }


box_data = []

print("\nBOX PLOT VALUES")
print("=" * 65)

for architecture, values in architectures.items():
    stats = calculate_box_stats(values)

    print(f"\n{architecture}")
    print(f"Q1: {stats['q1']}")
    print(f"Median: {stats['med']}")
    print(f"Q3: {stats['q3']}")
    print(f"Lower whisker: {stats['whislo']}")
    print(f"Upper whisker: {stats['whishi']}")
    print(f"Outliers: {stats['fliers']}")

    box_data.append({
        "label": architecture,
        **stats
    })


fig, ax = plt.subplots(figsize=(10, 5))

# Draw horizontal box plots.
# The box represents Q1 to Q3.
# The line inside represents the median.
# Whiskers show the non-outlier range.
# Separate points represent outliers.
ax.bxp(
    box_data,
    vert=False,
    showfliers=True
)

ax.set_title("Latency by Model Architecture")
ax.set_xlabel("Latency (ms)")
ax.set_ylabel("Architecture")

ax.set_xlim(0, 220)

ax.set_xticks(np.arange(0, 221, 10))
ax.grid(axis="x", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("latency_boxplot.png", dpi=300)
plt.show()
