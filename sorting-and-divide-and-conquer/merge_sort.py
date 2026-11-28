def merge_sort(papers):
    if len(papers) <= 1:
        return papers
    middle = len(papers) // 2
    left = merge_sort(papers[:middle])
    right = merge_sort(papers[middle:])
    return merge(left, right)
