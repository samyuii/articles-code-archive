"""Randomised and edge-case tests for the A4 listings. Run: python3 -I test_examples.py"""
import os, random, sys, tempfile
from pathlib import Path

def load(name, *, extra=""):
    ns = {}
    src = open(name).read()
    exec(compile(src.split("\n# Build the same")[0] + extra, name, "exec"), ns)
    return ns

recursive = load("folder_size.py")["folder_size"]
ns = load("folder_size.py"); exec(open("walk_version.py").read(), ns); walk = ns["folder_size"]
ns = {}; src = open("folder_size_safe.py").read().rsplit("\nprint", 1)[0]; exec(src, ns); safe = ns["folder_size"]
dict_size = {}; exec(open("tiny_tree.py").read().split("\nprint")[0], dict_size); dict_size = dict_size["size"]

def reference(top):                       # obviously correct; always called before any link is added
    return sum(p.stat().st_size for p in Path(top).rglob("*") if p.is_file())

def random_tree(rng, root, depth=0):
    for i in range(rng.randint(0, 4)):
        p = root / f"n{i}"
        if depth < 5 and rng.random() < 0.4:
            p.mkdir(); random_tree(rng, p, depth + 1)
        else:
            p.write_bytes(b"x" * rng.randint(0, 3000))

def flatten(d):
    return sum(flatten(v) if isinstance(v, dict) else v for v in d.values()) if isinstance(d, dict) else d

rng = random.Random(4)
trees = files_checked = 0
for t in range(300):
    with tempfile.TemporaryDirectory() as td:
        top = Path(td); random_tree(rng, top)
        ref = reference(top)
        assert recursive(top) == walk(top) == safe(top) == ref, t
        if t % 3 == 0:                    # add a symlink loop: safe and walk must ignore it
            dirs = [p for p in top.rglob("*") if p.is_dir()] + [top]
            os.symlink(top, rng.choice(dirs) / "loop")
            assert safe(top) == walk(top) == ref, t
            try: recursive(top); raise AssertionError("loop not detected")
            except OSError as e: assert e.errno == 40
        trees += 1

# edge cases
with tempfile.TemporaryDirectory() as td:
    top = Path(td)
    assert recursive(top) == walk(top) == safe(top) == 0           # empty folder
    f = top / "one.bin"; f.write_bytes(b"y" * 7)
    assert recursive(f) == walk(f) == safe(f) == 7                 # a single file
    (top / "a" / "b" / "c").mkdir(parents=True)
    assert recursive(top) == 7                                     # empty nested folders add 0

# dict version against flatten on random nested dicts
def rand_dict(rng, depth=0):
    return {f"k{i}": (rand_dict(rng, depth + 1) if depth < 6 and rng.random() < 0.35 else rng.randint(0, 999))
            for i in range(rng.randint(0, 5))}
for _ in range(2000):
    d = rand_dict(rng); assert dict_size(d) == flatten(d)
assert dict_size({}) == 0 and dict_size(5) == 5

# challenge answer: finds the root, returns None at the top
ns = {}; exec(open("challenge_answer.py").read().rsplit("\nprint", 1)[0], ns); fixed = ns["find_project_root"]
with tempfile.TemporaryDirectory() as td:
    proj = Path(td) / "weather-app"; (proj / "src" / "app").mkdir(parents=True); (proj / "pyproject.toml").touch()
    assert fixed(proj / "src" / "app") == proj and fixed(proj) == proj
    assert fixed(Path("/")) is None
print(f"all passed: {trees} random folder trees (100 with a symlink loop), 3 edge cases, 2000 random dict trees, challenge answer")
