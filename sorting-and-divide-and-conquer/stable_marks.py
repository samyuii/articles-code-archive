papers = [("Okafor", 72), ("Brandt", 85), ("Nakamura", 72),
          ("Abara", 85), ("Lindqvist", 64)]

by_name = sorted(papers)                          # alphabetical first
by_mark = sorted(by_name, key=lambda p: p[1], reverse=True)

for name, mark in by_mark:
    print(mark, name)
