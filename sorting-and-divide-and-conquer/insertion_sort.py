def insertion_sort(papers):
    result = []
    for paper in papers:
        i = len(result)
        while i > 0 and paper < result[i - 1]:
            i -= 1
        result.insert(i, paper)
    return result
