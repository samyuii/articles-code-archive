"""Compare the three folder_size versions on a fresh virtual environment (machine-specific numbers)."""
import subprocess, sys, tempfile
from pathlib import Path
here = Path(__file__).parent
ns = {}; exec((here / "folder_size.py").read_text().split("\n# Build the same")[0], ns); naive = ns["folder_size"]
exec((here / "walk_version.py").read_text(), ns); walk = ns["folder_size"]
ns2 = {}; exec((here / "folder_size_safe.py").read_text().rsplit("\nprint", 1)[0], ns2); safe = ns2["folder_size"]
with tempfile.TemporaryDirectory() as td:
    env = Path(td) / "venv"
    subprocess.run([sys.executable, "-m", "venv", str(env)], check=True, capture_output=True)
    links = [str(p.relative_to(env)) for p in env.rglob("*") if p.is_symlink()]
    print("links:", sorted(links))
    print(f"recursive {naive(env):,}  os.walk {walk(env):,}  skip-links {safe(env):,}")
    du = subprocess.run(["du", "-sb", str(env)], capture_output=True, text=True).stdout.split()[0]
    print(f"du -sb {int(du):,}")
