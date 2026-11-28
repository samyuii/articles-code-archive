"""Prints lo, hi and mid at every step of find_word (not shown in the article)."""
def find_word_traced(words, target):
    lo, hi = 0, len(words) - 1
    looks = 0
    while lo <= hi:
        mid = (lo + hi) // 2
        looks += 1
        w = words[mid]
        rel = "==" if w == target else ("<" if w < target else ">")
        print(f"  lo={lo} hi={hi} mid={mid} words[mid]={w!r} {rel} {target!r}")
        if w == target:
            print(f"  found at {mid} after {looks} looks")
            return mid
        elif w < target:
            lo = mid + 1
        else:
            hi = mid - 1
    print(f"  not found after {looks} looks; lo={lo} hi={hi}")
    return None

words = ["apple", "banana", "cherry", "grape", "lemon", "mango", "peach", "plum"]
for t in ["peach", "kiwi", "plum", "apple"]:
    print(t)
    find_word_traced(words, t)

def game(secret, n):
    low, high, guesses = 1, n, 0
    out = []
    while True:
        g = (low + high) // 2
        guesses += 1
        out.append(g)
        if g < secret: low = g + 1
        elif g > secret: high = g - 1
        else: return out
print("game 1..16, secret 13:", game(13, 16))
print("game 1..16, secret 16:", game(16, 16))
