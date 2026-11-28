def insertion_sort(papers):
    result = []
    for paper in papers:
        i = len(result)
        while i > 0 and paper < result[i - 1]:
            i -= 1
        result.insert(i, paper)
    return result


def merge(left, right):
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])    # one pile has run out, and the rest
    merged.extend(right[j:])   # of the other is already in order
    return merged


def merge_sort(papers):
    if len(papers) <= 1:
        return papers
    middle = len(papers) // 2
    left = merge_sort(papers[:middle])
    right = merge_sort(papers[middle:])
    return merge(left, right)
