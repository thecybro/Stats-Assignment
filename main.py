# from calc import mean, median, variance, standard_deviation, sample_standard_deviation
# from calc import frequencies, rel_frequencies, cum_frequencies, class_product, raw_sum_of_squares
# from calc import central_moment

# import polars as pl
# 
# df = pl.read_csv("data/perf.csv", columns=["Size (MB)"])
# size = df.to_series().to_list()

# Latency data extracted from the csv
latency = [24, 31, 72, 45, 27, 96, 35, 52, 29, 64, 41, 38, 81, 31, 48, 22, 118, 57, 42, 69, 26, 44, 33, 205]

# Accuracy data extracted from the csv
accuracy = [88.4, 90.2, 95.1, 93.0, 89.1, 96.4, 91.3, 93.8, 89.7, 94.6, 92.4, 91.9, 95.7, 90.6, 93.4, 86.9, 97.0, 94.1, 92.1, 94.9, 88.8, 92.9, 91.0, 97.4]

# Size data extracted from the csv
size = [14, 22, 180, 58, 16, 340, 30, 75, 18, 150, 49, 36, 220, 25, 66, 10, 520, 88, 41, 165, 15, 55, 28, 1250]

# Training data extracted from the csv
training = [6.5, 9.0, 41.5, 18.0, 7.2, 78.0, 11.5, 22.4, 8.1, 35.0, 15.6, 12.8, 52.3, 9.9, 20.1, 5.0, 112.0, 26.7, 14.3, 38.2, 6.9, 17.2, 10.6, 210.0]

# data = sorted(accuracy)

# print(f"Mean: {mean(size)}\n")
# print(f"Median: {median(accuracy)}\n")
# print(f"Standard deviation: {standard_deviation(accuracy)}\n")

# frequency_dict = frequencies(2, 86, accuracy)

# print(frequency_dict)
# print(rel_frequencies(frequency_dict))
# print(cum_frequencies(frequency_dict))
# print(class_product(frequency_dict))
# print(raw_sum_of_squares(frequency_dict))

# print(central_moment(4, size))