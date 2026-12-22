import argparse
import csv
import hashlib
import json
from pathlib import Path, PurePosixPath
import shutil
from tempfile import TemporaryDirectory
import time
from urllib.request import urlopen
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
CHUNK = 2 * 1024 ** 2
INDEX = json.loads((HERE / "assets.json").read_text(encoding="utf-8-sig"))
RELEASE = "https://github.com/persistence2022/20-code-and-data/releases/download/jacket-fatigue/"


def verify(path, row):
    if path.is_symlink() or path.stat().st_size != int(row["bytes"]):
        raise ValueError(f"Unexpected file or length for {path}")
    with path.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != row["sha256"]:
            raise ValueError(f"SHA-256 mismatch for {path}")


def fetch(root, item, offline):
    name = item["file"]
    if Path(name).name != name or any(c in name for c in "\\/:"):
        raise ValueError(name)
    target = root / name
    if target.exists() or offline:
        verify(target, item)
        return target
    for trial in range(4):
        try:
            with TemporaryDirectory(dir=root) as work:
                temp = Path(work) / name
                with urlopen(RELEASE + name, timeout=180) as src, temp.open("xb") as dst:
                    shutil.copyfileobj(src, dst, CHUNK)
                verify(temp, item)
                if target.exists():
                    raise FileExistsError(target)
                temp.rename(target)
            return target
        except (OSError, ValueError) as error:
            if trial == 3:
                raise
            print(error, flush=True)
            time.sleep(5 * (trial + 1))


def destination(base, name):
    p = PurePosixPath(name)
    if ("\\" in name or ":" in name or ".." in p.parts or
            not p.parts or p.parts[0] != "Data and Code"):
        raise ValueError(name)
    dest = base.joinpath(*p.parts)
    if not dest.resolve().is_relative_to(base):
        raise ValueError(name)
    dest.parent.mkdir(parents=True, exist_ok=True)
    return dest


def extract(folder, files):
    parts = {}
    for item, source in files:
        if item["target"]:
            parts.setdefault(item["target"], []).append(source)
            continue
        with ZipFile(source) as z:
            for component in z.infolist():
                if component.is_dir():
                    continue
                path = destination(folder, component.filename)
                with z.open(component) as body, path.open("xb") as out:
                    shutil.copyfileobj(body, out, CHUNK)
    for name, pieces in parts.items():
        with destination(folder, name).open("xb") as out:
            for piece in sorted(pieces):
                with piece.open("rb") as body:
                    shutil.copyfileobj(body, out, CHUNK)


def verify_tree(folder):
    manifest = folder / "Data and Code" / "files.csv"
    expected = {manifest}
    with manifest.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            p = destination(folder, "Data and Code/" + row["path"])
            if p in expected:
                raise ValueError(f"Repeated entry for {p}")
            expected.add(p)
            verify(p, row)
    actual = {f for f in (folder / "Data and Code").rglob("*") if f.is_file()}
    if expected != actual or len(actual) != INDEX["file_count"]:
        raise ValueError("The set of extracted files differs from the manifest.")
    if sum(p.stat().st_size for p in actual) != INDEX["bytes"]:
        raise ValueError("The extracted byte count differs from the dataset index.")


def main():
    parser = argparse.ArgumentParser(description="Download and assemble the jacket fatigue dataset with Python 3.11 or newer.")
    parser.add_argument("directory", type=Path, help="New output directory")
    parser.add_argument("--cache", type=Path, default=Path("jacket-archives"))
    parser.add_argument("--compact", action="store_true", help="Use the small example only")
    parser.add_argument("--offline", action="store_true", help="Only use files already in the cache")
    args = parser.parse_args()
    output = args.directory.resolve()
    cache = args.cache.resolve()
    if output.exists() or cache.is_relative_to(output):
        parser.error("Choose a new output directory separate from the download cache.")
    cache.mkdir(parents=True, exist_ok=True)
    records = [INDEX["compact"]] if args.compact else INDEX["archives"]
    inputs = []
    for i, record in enumerate(records, 1):
        print(f"{i}/{len(records)}  {record['file']}", flush=True)
        inputs.append((record, fetch(cache, record, args.offline)))
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as work:
        stage = Path(work) / "dataset"
        extract(stage, inputs)
        if not args.compact:
            verify_tree(stage)
        if output.exists():
            raise FileExistsError(output)
        stage.rename(output)
    print(output / "Data and Code")


if __name__ == "__main__":
    main()
