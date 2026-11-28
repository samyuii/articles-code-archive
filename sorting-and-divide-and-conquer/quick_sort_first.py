def quick_sort(papers):
    if len(papers) <= 1:
        return papers
    pivot = papers[0]
    smaller, larger = [], []
    for paper in papers[1:]:
        if paper < pivot:
            smaller.append(paper)
        else:
            larger.append(paper)
    return quick_sort(smaller) + [pivot] + quick_sort(larger)
