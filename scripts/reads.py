"""Which files of a vault copy a chat touched, from their access and change times.

    python3 reads.py reset   <vault>             before a chat: every file's access time set to 2000-01-01
    python3 reads.py collect <vault> <out.json>  after it: the files read and written since the reset

Works on a file system mounted with relatime (the default): a file whose access time is older
than a day gets a new one when it is read. A tool that scans the whole vault (a vault check, a
search) touches every file it scans, so `collect` also reports how many files were touched in all;
a chat whose count is close to the vault's size has run such a scan.
"""
import json, os, sys, time

OLD = time.mktime((2000, 1, 1, 0, 0, 0, 0, 0, -1))
MARK = ".bench-reset"  # kept beside the vault folder, never inside it


def mark(v):
    v = os.path.abspath(v)
    return os.path.join(os.path.dirname(v), MARK)


def files(v):
    for d, dirs, fs in os.walk(v):
        dirs[:] = [x for x in dirs if not x.startswith(".")]
        for f in fs:
            if not f.startswith("."):
                yield os.path.join(d, f)


def reset(v):
    for p in files(v):
        st = os.stat(p)
        os.utime(p, (OLD, st.st_mtime))
    with open(mark(v), "w") as f:
        f.write(str(time.time()))
    print("reset", sum(1 for _ in files(v)), "files")


def collect(v, out):
    since = float(open(mark(v)).read())
    read, written, total = [], [], 0
    for p in files(v):
        total += 1
        st = os.stat(p); rel = os.path.relpath(p, v)
        if st.st_mtime >= since:
            written.append({"file": rel, "chars": len(open(p, encoding="utf-8", errors="replace").read())})
        elif st.st_atime > OLD + 86400:
            read.append({"file": rel, "chars": len(open(p, encoding="utf-8", errors="replace").read())})
    res = {"files_in_vault": total, "read": sorted(read, key=lambda x: x["file"]), "written": sorted(written, key=lambda x: x["file"]),
           "read_chars": sum(x["chars"] for x in read), "scan_suspected": total > 0 and len(read) + len(written) >= 0.8 * total}
    json.dump(res, open(out, "w"), indent=1, ensure_ascii=False)
    print(f"read {len(read)} files ({res['read_chars']} chars), wrote {len(written)}, of {total}; scan suspected: {res['scan_suspected']}")


if __name__ == "__main__":
    {"reset": lambda: reset(sys.argv[2]), "collect": lambda: collect(sys.argv[2], sys.argv[3])}[sys.argv[1]]()
