"""Сортировки целых чисел без изменения исходного списка."""


def _validate_data(data: list[int]) -> None:
    if not isinstance(data, list) or any(type(x) is not int for x in data):
        raise TypeError("data must be a list of integers")


def bubble_sort(data: list[int]) -> list[int]:
    """Возвращает новый список. Неверный тип вызывает TypeError."""
    _validate_data(data)
    result = data.copy()
    for i in range(len(result) - 1):
        swapped = False
        for j in range(len(result) - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return result


def merge_sort(data: list[int]) -> list[int]:
    """Возвращает новый список. Неверный тип вызывает TypeError."""
    _validate_data(data)
    return _merge_sort(data.copy())


def _merge_sort(data: list[int]) -> list[int]:
    if len(data) <= 1:
        return data
    middle = len(data) // 2
    left = _merge_sort(data[:middle])
    right = _merge_sort(data[middle:])
    return _merge(left, right)


def _merge(left: list[int], right: list[int]) -> list[int]:
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result
