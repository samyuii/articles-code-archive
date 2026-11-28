import random

def quick_sort(papers):
    if len(papers) <= 1:
        return papers
    pivot = random.choice(papers)
    smaller, same, larger = [], [], []
    for paper in papers:
        if paper < pivot:
            smaller.append(paper)
        elif pivot < paper:
            larger.append(paper)
        else:
            same.append(paper)
    return quick_sort(smaller) + same + quick_sort(larger)
