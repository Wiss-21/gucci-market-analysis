"""Download the Gucci price lists (DBQ / Data Boutique, Hugging Face) into data/raw/.
Run from the project folder:  python src/download_gucci.py
Files already present are skipped. The licence is listed as unknown: do not republish the raw files."""
import json, os, sys, urllib.request

MARKETS = ["Germany", "Sweden", "United.States", "Canada", "Australia", "Hong.Kong", "South.Korea"]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "raw")
os.makedirs(OUT, exist_ok=True)

for m in MARKETS:
    dest = os.path.join(OUT, f"gucci_{m}.parquet")
    if os.path.exists(dest):
        print("have", m); continue
    repo = f"DBQ/Gucci.Product.prices.{m}"
    tree = json.load(urllib.request.urlopen(f"https://huggingface.co/api/datasets/{repo}/tree/main?recursive=true", timeout=60))
    files = [t["path"] for t in tree if t["path"].endswith(".parquet")]
    if len(files) != 1:
        sys.exit(f"{repo}: expected one parquet file, found {files}")
    print("downloading", m, files[0])
    urllib.request.urlretrieve(f"https://huggingface.co/datasets/{repo}/resolve/main/{files[0]}", dest)
print("done")
