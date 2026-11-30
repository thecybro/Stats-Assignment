
def sorted(numbers):
    n = len(numbers)

    for i in range(n):
        swapped = False

        for j in range(n-i-1):
            if numbers[j] > numbers[j+1]:
                numbers[j], numbers[j+1] = numbers[j+1], numbers[j]
                swapped = True

        if not swapped:
            break

    return numbers


def mean(numbers):
    sum = 0
    n = len(numbers)
    for num in numbers:
        sum += num

        # print(f"From mean(): Num: {num}")

    mean = sum/n

    # print(f"From mean(): Mean: {sum}/{n}")
    
    return mean
    
def median(numbers):
    numbers = sorted(numbers)
    n = len(numbers)

    mid = n // 2

    median = 0
    if n % 2 == 0:
        # -1 for first item or +1 for second item
        # because python follows 0 based-indexing
        median =  (numbers[mid-1] + numbers[mid]) / 2
        # print(f"From median(): First num: {numbers[mid-1]} Second num: {numbers[mid]}")
        # print(f"From median(): Median: ({numbers[mid-1]} + {numbers[mid]})/2")
        
    else:
        median =  numbers[mid]
        # print(f"From median(): Median: {median}")

    return median

def mode(numbers):
    dict = {}

    for num in numbers:
        count = dict.get(num, 0);
        dict[num] = count + 1

    max_count = max([val for key, val in dict.items()])

    modes = []
    for key, val in dict.items():
        if val == max_count:
            modes.append(key)

    return modes

def central_moment(degree: int, numbers: list) -> float:
    mn = mean(numbers)
    # val = [(x-mn)**degree for x in numbers]
    val = []
    for x in numbers:
        v = (x-mn)**degree;
        val.append(v)
        # print(f"({x}-{mn})^2 = {v}")
    sum = 0
    for num in val:
        sum += num

        # print(f"From Variance(): Num: {num}")

    print(f"From central moment(): Sum: {sum}")
    # print(f"From Variance(): {sum}/{len(numbers)}")
    return (sum / len(numbers))

def sample_central_moment(degree: int, numbers: list) -> float:
    mn = mean(numbers)
    # val = [(x-mn)**degree for x in numbers]
    val = []
    for x in numbers:
        v = (x-mn)**degree;
        val.append(v)
        # print(f"({x}-{mn})^2 = {v}")
    sum = 0
    for num in val:
        sum += num

        # print(f"From Variance(): Num: {num}")

    # print(f"From Variance(): ({sum}/{len(numbers)}-1)")
    return (sum / (len(numbers) - 1))

def variance(numbers: list) -> float:
    return central_moment(2, numbers)

def standard_deviation(numbers: list) -> float:
    return variance(numbers)**(1/2)

def sample_variance(numbers: list) -> float:
    return sample_central_moment(2, numbers)

def sample_standard_deviation(numbers: list) -> float:
    return sample_variance(numbers)**(1/2)

def frequencies(diff: int, min: int, numbers: list) -> dict:
    dict = {}
    i = 1
    # total = 0
    while i <= len(numbers):
        for num in numbers:
            if min <= num < min + diff:
                count = dict.get(min+1, 0) + 1
                # total += count
                dict[min+1] = count

        min += diff
        i += 1
        continue

    # dict["total"] = total
    
    return dict

def rel_frequencies(freq_dict: dict) -> dict:
    dict = {}
    n = 0
    # total = 0
    for val in freq_dict.values():
        n += val
    for key, val in freq_dict.items():
        freq = val / n
        # total += freq
        dict[key] = freq

    # dict["total"] = f"{total*100}%"

    return dict

def cum_frequencies(freq_dict: dict) -> dict:
    dict = {}
    # total_freq = 0
    for key, val in freq_dict.items():
        # total_freq += val
        dict[key] = val

    # dict["total"] = total_freq

    return dict

def class_product(freq_dict: dict) -> dict:
    """
        Product of class midpoint(x) and frequency(f)
        aka fx
    """
    dict = {}
    total = 0
    for key, val in freq_dict.items():
        count = val * key
        total += count
        dict[key] = count

    dict["total"] = total

    return dict

def raw_sum_of_squares(freq_dict: dict) -> dict:
    """
        Product of class midpoint(x)^2 and frequency(f)
        aka fx^2 (f* sqr(x))
    """
    dict = {}
    total = 0
    for key, val in freq_dict.items():
        count = val * (key**2)
        total += count
        dict[key] = count

    dict["total"] = total

    return dict