"""Implementasi dua variasi Merge Sort untuk data Spotify."""

def comes_before_or_equal(a, b):
    """
    Prioritas:
    1) popularity lebih besar lebih dahulu (descending)
    2) jika sama, tempo lebih kecil lebih dahulu (ascending)
    3) jika kedua kunci sama, pertahankan urutan relatif (stabil)
    """
    if a["popularity"] != b["popularity"]:
        return a["popularity"] > b["popularity"]
    if a["tempo"] != b["tempo"]:
        return a["tempo"] < b["tempo"]
    return True


def merge(left, right):
    """Menggabungkan dua bagian yang sudah terurut."""
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if comes_before_or_equal(left[i], right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def recursive_merge_sort(data):
    """Top-Down Merge Sort: membagi data dengan pemanggilan rekursif."""
    if len(data) <= 1:
        return data.copy()

    middle = len(data) // 2
    left = recursive_merge_sort(data[:middle])
    right = recursive_merge_sort(data[middle:])
    return merge(left, right)


def iterative_merge_sort(data):
    """Bottom-Up Merge Sort: menggabungkan bagian dengan ukuran bertahap."""
    n = len(data)
    source = data.copy()
    width = 1

    while width < n:
        merged = []
        start = 0

        while start < n:
            middle = min(start + width, n)
            end = min(start + 2 * width, n)

            left = source[start:middle]
            right = source[middle:end]
            merged.extend(merge(left, right))

            start += 2 * width

        source = merged
        width *= 2

    return source
