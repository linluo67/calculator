def mean(numbers):
    if not numbers:
        raise ValueError("List cannot be empty")
    return sum(numbers) / len(numbers)


def median(numbers):
    if not numbers:
        raise ValueError("List cannot be empty")
    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
    return sorted_nums[mid]


def mode(numbers):
    if not numbers:
        raise ValueError("List cannot be empty")
    frequency = {}
    for num in numbers:
        frequency[num] = frequency.get(num, 0) + 1
    max_freq = max(frequency.values())
    modes = [k for k, v in frequency.items() if v == max_freq]
    return modes[0] if len(modes) == 1 else modes


def variance(numbers):
    if len(numbers) < 2:
        raise ValueError("List must have at least 2 elements")
    avg = mean(numbers)
    return sum((x - avg) ** 2 for x in numbers) / (len(numbers) - 1)


def std_deviation(numbers):
    return variance(numbers) ** 0.5


def data_range(numbers):
    if not numbers:
        raise ValueError("List cannot be empty")
    return max(numbers) - min(numbers)
