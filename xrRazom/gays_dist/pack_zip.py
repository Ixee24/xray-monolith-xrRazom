"""Create a ZIP archive with POSIX '/' separators (required by Android/ZArchiver)."""
import os
import sys
import zipfile


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit("Usage: pack_zip.py <src_dir> <out_zip>")
    src_dir, out_zip = sys.argv[1], sys.argv[2]
    count = 0
    with zipfile.ZipFile(out_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=5) as zf:
        for dp, dns, fns in os.walk(src_dir):
            dns.sort()
            for fn in sorted(fns):
                full = os.path.join(dp, fn)
                arc = os.path.relpath(full, src_dir).replace("\\", "/")
                if "\\" in arc:
                    raise SystemExit(f"Backslash remained in archive path: {arc}")
                zf.write(full, arc)
                count += 1
    size_mb = os.path.getsize(out_zip) / (1024 * 1024)
    print(f"Packed {count} files into {out_zip} ({size_mb:.1f} MB) with POSIX '/' paths")


if __name__ == "__main__":
    main()
