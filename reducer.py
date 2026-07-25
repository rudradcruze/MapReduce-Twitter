from collections import defaultdict


def reduce_sum(mapped_data):
    result = defaultdict(int)

    for key, value in mapped_data:
        result[key] += value

    return result
