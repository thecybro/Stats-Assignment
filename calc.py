"""
    This is the improved version of the messy code that was previously
    commited. 

    I have made the names of the functions more clear and after researching;
    also fixed some mistakes that I had made previously.

    And have also added comments as explanations of what the functions do
"""

def bubble_sort(numbers: list) -> list:
    """
    This function sorts numbers in ascending order using Bubble Sort algorithm.
    The reason I chose this algorithm is that it's easy to understand and
    implement.

    Each pass we make compares elements and swaps them
    when they are in the wrong order.
    For example:
        if a > b -> swap
    """
    numbers = numbers.copy() # We dont want to change the original list, so we copy
    n = len(numbers)

    for i in range(n):
        swapped = False

        for j in range(n - i - 1):
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
                swapped = True

        if not swapped:
            break

    return numbers


def mean(numbers: list) -> float:
    """
    Arithmetic mean = sum(xi) / n

    Add all observations and divide by the number of observations.
    """
    total = 0

    for num in numbers:
        total += num

    return total / len(numbers)


def median(numbers: list) -> float:
    """
    Median:

    First sort the observations in ascending order; or else,
    we would get wrong answer

    For odd value of n:
        Median is the (n+1)/2 th term of the list

    For even value of n:
        Media is the ((n/2)th term + (n/2 + 1)th term)/2 of the list

    Python uses zero-based indexing, so the actual indices
    are adjusted by one.
    """
    numbers = bubble_sort(numbers)
    n = len(numbers)
    mid = n // 2 # For floor division; which removes the decimals

    if n % 2 == 0:
        return (numbers[mid - 1] + numbers[mid]) / 2

    return numbers[mid]


def quartiles(numbers: list) -> tuple:
    """
    This function calculates Q1 and Q3.

    Q1 = median of the lower half of the sorted observations.
    Q3 = median of the upper half of the sorted observations.

    If the number of observation we have made is odd; we dont
    consider the overall median of it
    """
    numbers = bubble_sort(numbers)
    n = len(numbers)
    mid = n // 2

    # If we have even number of observations
    if n % 2 == 0:
        lower_half = numbers[:mid] # From first to mid element
        upper_half = numbers[mid:] # From mid to last element
    else:
        lower_half = numbers[:mid]
        upper_half = numbers[mid + 1:]

    q1 = median(lower_half)
    q3 = median(upper_half)

    return q1, q3


# Here, we return list instead of float because there could be many
# modes
def mode(numbers: list) -> list:
    """
    Mode: the observation(s) occurring most frequently.

    More than one mode may exist.
    """
    counts = {}

    for num in numbers:
        counts[num] = counts.get(num, 0) + 1

    max_count = max(counts.values())

    return [
        key for key, count in counts.items()
        if count == max_count
    ]


def central_moment(degree: int, numbers: list) -> float:
    """
    Population central moment:

        moment = sum((xi - mean)^r) / n

        Here; r (degree) determines what the order of the moment
        would be

    Examples:
        r = 2: second central moment
        r = 3: third central moment
        r = 4: fourth central moment
    """
    mn = mean(numbers)

    total = 0
    for x in numbers:
        total += (x - mn) ** degree

    return total / len(numbers)

"""
    The only difference between central moment and sample central moment
    is that central moment is `/n` and sample central moment is `/n`
"""
def sample_central_moment(degree: int, numbers: list) -> float:
    """
    This function calculates a central deviation sum divided by n - 1:

        sum((xi - mean)^r) / (n - 1)

    For degree = 2, this gives the unbiased sample variance.
    """
    mn = mean(numbers)

    total = 0
    for x in numbers:
        total += (x - mn) ** degree

    return total / (len(numbers) - 1)


def variance(numbers: list) -> float:
    """
    Population variance = sum((xi - mean)^2) / n

    Variance is just a central moment with degree 2;
    so we cna reuse that function
    """
    return central_moment(2, numbers)


def standard_deviation(numbers: list) -> float:
    """
    Standard deviation (for whole population)
    is just sqrt(variance)
    """
    return variance(numbers) ** 0.5

"""
    It's the same incase of variance vs sample variance;
    we use `/n-1` for sample_
"""
def sample_variance(numbers: list) -> float:
    """
    Sample variance (s^2) = sum((xi - mean)^2) / (n - 1)
    """
    return sample_central_moment(2, numbers)


def sample_standard_deviation(numbers: list) -> float:
    """
    Sample standard deviation (s) = sqrt(s^2)
    """
    return sample_variance(numbers) ** 0.5


def skewness(numbers: list) -> float:
    """
    Moment coefficient of skewness
        gamma1 = mu3 / (mu2)^(3/2)

    mu2 = second population central moment.
    mu3 = third population central moment.

     This is the uncorrected moment coefficient, not the
     bias corrected sample skewness.
    """
    mu2 = central_moment(2, numbers)
    mu3 = central_moment(3, numbers)

    return mu3 / (mu2 ** 1.5)


def excess_kurtosis(numbers: list) -> float:
    """
    Moment coefficient of excess kurtosis
        gamma2 = (mu4 / mu2^2) - 3

    mu2 = second population central moment.
    mu4 = fourth population central moment.

    Subtracting 3 converts ordinary kurtosis into excess
    kurtosis

    This is the uncorrected moment coefficient
    """
    mu2 = central_moment(2, numbers)
    mu4 = central_moment(4, numbers)

    return (mu4 / (mu2 ** 2)) - 3

# Improved version of the previous function
def frequencies(diff: int, start: int, numbers: list) -> dict:
    """
    Construct a grouped frequency distribution.

    diff = class width
    start = lower boundary of the first class

    Dictionary keys represent class lower boundaries.
    Each class includes its lower boundary but excludes
    its upper boundary.
    """
    if not numbers:
        return {}

    result = {}
    upper_limit = max(numbers)

    while start <= upper_limit:
        result[start] = 0

        for num in numbers:
            if start <= num < start + diff:
                result[start] += 1

        start += diff

    return result


def rel_frequencies(freq_dict: dict) -> dict:
    """
    Relative frequency:

        Relative frequency = f / n

    where f is class frequency and n is total frequency.
    """
    total = sum(freq_dict.values())

    return {
        key: value / total
        for key, value in freq_dict.items()
    }


def cum_frequencies(freq_dict: dict) -> dict:
    """
    Cumulative frequency
        CFi = f1 + f2 + ... + fi
    """
    result = {}
    cum = 0

    for key, value in freq_dict.items():
        cum += value
        result[key] = cum

    return result


def class_product(freq_dict: dict) -> dict:
    """
    Calculate fx for grouped data or data classified into classes (86-88, 88-90 etc)

    x = class midpoint
    f = class frequency
    """
    result = {}
    total = 0

    for key, value in freq_dict.items():
        product = value * key
        total += product
        result[key] = product

    result["total"] = total
    return result


def raw_sum_of_squares(freq_dict: dict) -> dict:
    """
    Calculate f*x^2 for grouped data or data we have classified into classes
    like 86-88, 88-90 etc

    x = class midpoint
    f = class frequency
    """
    result = {}
    total = 0

    for key, value in freq_dict.items():
        product = value * (key ** 2)
        total += product
        result[key] = product

    result["total"] = total
    return result
