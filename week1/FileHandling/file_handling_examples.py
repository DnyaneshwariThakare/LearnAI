"""Examples of Python file handling: open, read, write, paths, CSV, JSON, etc.

All files are created inside a temporary directory that is deleted at the end,
so running this script leaves nothing behind.
"""
import csv
import json
import os
import pickle
import shutil
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")  # Let the console print Unicode characters without encoding errors.


def section(title):
    print(f"\n=== {title} ===")


# Keep example files in a temporary folder so they do not overwrite your own files.
workdir = tempfile.mkdtemp(prefix="file_examples_")
os.chdir(workdir)
print("Working in:", workdir)

# ---------------------------------------------------------------- Writing
section("Writing: open(..., 'w') / write / writelines")
# Use a with block so Python closes the file automatically when the block ends,
# even if an exception occurs. There is no need to call f.close() yourself.
# encoding="utf-8" tells Python how to convert text to bytes and back.
with open("sample.txt", "w", encoding="utf-8") as f:   # Create the file, or erase its existing contents.
    f.write("Line 1\n")
    f.write("Line 2\n")
    f.writelines(["Line 3\n", "Line 4\n"])             # Include \n yourself; writelines() adds no line breaks.
    print("hello", "world", file=f)                    # Send output to the file; print() adds a newline.

# ---------------------------------------------------------------- Reading
section("Reading: read / readline / readlines / iteration")
with open("sample.txt", "r", encoding="utf-8") as f:
    print(repr(f.read()))                  # Read the whole file; repr() makes line breaks visible as \n.

with open("sample.txt", encoding="utf-8") as f:
    print(repr(f.read(6)))                 # Read six characters and advance the file position.
    print(repr(f.readline()))              # Read from that position to the end of the current line.
    print(f.readlines())                   # Return the remaining lines as a list, including their line breaks.

with open("sample.txt", encoding="utf-8") as f:
    for line in f:                         # Read one line at a time without loading the whole file into memory.
        print(line.rstrip("\n"))

# ---------------------------------------------------------------- Appending
section("Appending: mode 'a'")
# Mode 'a' keeps existing contents and adds new text at the end of the file.
with open("sample.txt", "a", encoding="utf-8") as f:
    f.write("Appended line\n")
with open("sample.txt", encoding="utf-8") as f:
    print(f.read())

# ---------------------------------------------------------------- Modes
section("File modes")
modes = {
    "r": "read (default), error if missing",
    "w": "write, truncate or create",
    "a": "append, create if missing",
    "x": "exclusive create, error if exists",
    "r+": "read and write, no truncate",
    "w+": "read and write, truncate",
    "a+": "read and append",
    "b": "binary flag, e.g. 'rb', 'wb'",
    "t": "text flag (default)",
}
for m, desc in modes.items():
    print(f"{m:>3} -> {desc}")

try:
    with open("sample.txt", "x") as f:
        pass
except FileExistsError as e:
    print("Mode 'x' on existing file:", type(e).__name__)

# ---------------------------------------------------------------- seek / tell
section("seek / tell / r+")
with open("sample.txt", "r+", encoding="utf-8") as f:
    print("position:", f.tell())
    f.seek(7)                              # Move to byte offset 7; these sample characters each use one byte.
    print(repr(f.readline()))
    f.seek(0)
    f.write("LINE")                        # Replace the first four characters; keep the rest of the file.
    f.seek(0)
    print(repr(f.readline()))

# ---------------------------------------------------------------- File object attributes
section("File object attributes")
f = open("sample.txt", encoding="utf-8")
print(f.name, f.mode, f.closed, f.encoding)
print(f.readable(), f.writable(), f.seekable())
f.close()                                  # Without a with block, close the file yourself to release its resources.
print("closed:", f.closed)

# ---------------------------------------------------------------- Error handling
section("Error handling")
try:
    open("does_not_exist.txt")
except FileNotFoundError as e:
    print("FileNotFoundError:", e.strerror)
try:
    open(workdir)                          # A directory cannot be opened as a regular file.
except (IsADirectoryError, PermissionError) as e:
    print(type(e).__name__)

# ---------------------------------------------------------------- Binary files
section("Binary files: 'wb' / 'rb'")
# Binary mode reads and writes bytes directly, without converting them to text.
data = bytes([0, 1, 2, 255, 128])
with open("data.bin", "wb") as f:
    f.write(data)
with open("data.bin", "rb") as f:
    content = f.read()
print(content, list(content))

# ---------------------------------------------------------------- os / os.path
section("os and os.path")
print(os.path.exists("sample.txt"), os.path.isfile("sample.txt"), os.path.isdir(workdir))
print("size:", os.path.getsize("sample.txt"), "bytes")
print(os.path.basename("/a/b/c.txt"), os.path.dirname("/a/b/c.txt"))
print(os.path.splitext("report.final.pdf"))
print(os.path.join("folder", "sub", "file.txt"))
print(os.path.abspath("sample.txt") == os.path.join(workdir, "sample.txt"))
os.makedirs("a/b/c", exist_ok=True)        # Create missing parent folders; allow the target folder to exist already.
print(sorted(os.listdir(".")))
os.rename("data.bin", "renamed.bin")
os.remove("renamed.bin")
os.rmdir("a/b/c")                          # Remove this folder only if it is empty.
print(sorted(os.listdir(".")))

# ---------------------------------------------------------------- pathlib
section("pathlib (modern approach)")
p = Path("notes.txt")
# Path read/write helpers open and close the file automatically.
p.write_text("first\nsecond\nthird\n", encoding="utf-8")
print(p.read_text(encoding="utf-8").splitlines())
print(p.exists(), p.is_file(), p.name, p.stem, p.suffix, p.parent)
print(p.stat().st_size, "bytes")
print(p.resolve() == Path(workdir, "notes.txt").resolve())
print(Path("a") / "b" / "c.txt")           # Use / to join path parts with the platform's path separator.
p.write_bytes(b"raw bytes")
print(p.read_bytes())
p.rename("notes_renamed.txt")
print(sorted(x.name for x in Path(".").iterdir()))
print([x.name for x in Path(".").glob("*.txt")])
print([x.name for x in Path(".").rglob("*.txt")])  # Find matching files in this folder and all subfolders.
Path("notes_renamed.txt").unlink()         # Delete the file at this path.
Path("newdir/inner").mkdir(parents=True, exist_ok=True)
print(Path("newdir/inner").is_dir())
Path("tmp.txt").touch()                    # Create an empty file, or update its modification time if it exists.
print(Path("tmp.txt").exists())

# ---------------------------------------------------------------- Walk
section("os.walk")
Path("tree/x").mkdir(parents=True, exist_ok=True)
Path("tree/one.txt").write_text("1")
Path("tree/x/two.txt").write_text("2")
# Visit each folder, returning its path, immediate subfolders, and filenames.
for root, dirs, files in os.walk("tree"):
    print(root, dirs, files)

# ---------------------------------------------------------------- shutil
section("shutil: copy / move / delete trees")
shutil.copy("sample.txt", "sample_copy.txt")        # Copy the file's contents and permission bits.
shutil.copytree("tree", "tree_copy")                # Copy the folder and all of its contents.
shutil.move("sample_copy.txt", "tree_copy/moved.txt")
print(sorted(os.listdir("tree_copy")))
shutil.rmtree("tree_copy")                          # Delete the folder and everything inside it.
print(os.path.exists("tree_copy"))

# ---------------------------------------------------------------- CSV
section("CSV: csv.writer / csv.reader / DictWriter / DictReader")
rows = [["name", "age", "city"], ["Ann", 30, "Pune"], ["Bob", 25, "Delhi"]]
# newline="" lets the csv module handle line endings, preventing extra blank lines on Windows.
with open("people.csv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(rows)
with open("people.csv", newline="", encoding="utf-8") as f:
    for row in csv.reader(f):
        print(row)

with open("people_dict.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["name", "age"])
    w.writeheader()
    w.writerow({"name": "Cy", "age": 35})
    w.writerow({"name": "Di", "age": 28})
with open("people_dict.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        print(dict(row))

# ---------------------------------------------------------------- JSON
section("JSON: dump / load / dumps / loads")
# dump/load work with open files; dumps/loads convert between Python objects and JSON strings.
payload = {"name": "Ann", "skills": ["python", "sql"], "active": True, "score": None}
with open("data.json", "w", encoding="utf-8") as f:
    json.dump(payload, f, indent=2)
with open("data.json", encoding="utf-8") as f:
    loaded = json.load(f)
print(loaded == payload)
text = json.dumps(payload, sort_keys=True)
print(text)
print(json.loads(text)["skills"])

# ---------------------------------------------------------------- Pickle
section("pickle (Python-only binary serialization)")
obj = {"set": {1, 2}, "tuple": (1, 2), "list": [1, 2]}
with open("obj.pkl", "wb") as f:
    pickle.dump(obj, f)
with open("obj.pkl", "rb") as f:
    print(pickle.load(f))                  # Only load trusted pickle files: loading can execute arbitrary code.

# ---------------------------------------------------------------- Encoding
section("Encodings")
with open("utf8.txt", "w", encoding="utf-8") as f:
    f.write("héllo – ❤")
with open("utf8.txt", "rb") as f:
    print(f.read())
with open("utf8.txt", encoding="utf-8") as f:
    print(f.read())
with open("bad.txt", "wb") as f:
    f.write(b"caf\xe9")                    # Encode é as a Latin-1 byte, which is invalid here as UTF-8.
try:
    open("bad.txt", encoding="utf-8").read()
except UnicodeDecodeError:
    print("UnicodeDecodeError -> use errors='replace' or the right encoding")
print(open("bad.txt", encoding="utf-8", errors="replace").read())
print(open("bad.txt", encoding="latin-1").read())

# ---------------------------------------------------------------- Practical examples
section("Practical examples")
# Read the text, then count lines, whitespace-separated words, and characters.
with open("notes.txt" if os.path.exists("notes.txt") else "sample.txt", encoding="utf-8") as f:
    content = f.read()
print(len(content.splitlines()), "lines,", len(content.split()), "words,", len(content), "chars")

# Read 16 bytes at a time to limit memory use; an empty result ends the loop.
with open("sample.txt", "rb") as f:
    while chunk := f.read(16):
        print(len(chunk), end=" ")
print()

# Keep replacing last while reading, so it holds the final line when the loop ends.
with open("sample.txt", encoding="utf-8") as f:
    last = None
    for last in f:
        pass
print("last line:", last.strip())

# Start numbering at 1 to report the line numbers containing either spelling.
with open("sample.txt", encoding="utf-8") as f:
    hits = [i for i, line in enumerate(f, 1) if "Line" in line or "LINE" in line]
print("matching lines:", hits)

# Write a complete temporary file first, then atomically replace the destination
# on the same filesystem so readers do not see a partially written JSON file.
tmp_path = "config.json.tmp"
with open(tmp_path, "w", encoding="utf-8") as f:
    json.dump({"version": 2}, f)
os.replace(tmp_path, "config.json")
print(Path("config.json").read_text())

# The with block closes this temporary file automatically. delete=False keeps
# it on disk afterward so we can read it, then remove it ourselves.
with tempfile.NamedTemporaryFile("w+", suffix=".txt", delete=False) as tf:
    tf.write("temporary data")
    tmp_name = tf.name
print(Path(tmp_name).read_text())
os.remove(tmp_name)

# ---------------------------------------------------------------- Cleanup
# Leave the temporary folder before deleting it and all example files inside it.
os.chdir(Path(workdir).parent)
shutil.rmtree(workdir)
print("\nCleaned up:", not os.path.exists(workdir))
