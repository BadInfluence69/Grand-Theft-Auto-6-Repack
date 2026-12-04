import os
import shutil
import subprocess

OUTPUT_DIR = "downloads"
PREFIX = "Grand_Theft_Auto_VI_Xbox_Recompile_--_fitgirl-repacks.site_--_.part"
TOTAL_PARTS = 76
RAR_MAGIC = b"Rar!\x1a\x07"

def find_extractor():
    candidates = [
        shutil.which("unrar"),
        shutil.which("rar"),
        shutil.which("7z"),
        r"C:\Program Files\WinRAR\UnRAR.exe",
        r"C:\Program Files (x86)\WinRAR\UnRAR.exe",
        r"C:\Program Files\7-Zip\7z.exe",
        r"C:\Program Files (x86)\7-Zip\7z.exe",
    ]
    for path in candidates:
        if path and os.path.exists(path):
            return path
    return None

def main():
    missing = []
    bad_header = []
    small_files = []
    total_bytes = 0

    for i in range(1, TOTAL_PARTS + 1):
        filename = f"{PREFIX}{i:02d}.rar"
        filepath = os.path.join(OUTPUT_DIR, filename)

        if not os.path.exists(filepath):
            missing.append(filename)
            continue

        size = os.path.getsize(filepath)
        total_bytes += size

        # Parts 1-75 should all be ~2 GB; part 76 is the remainder
        if i < TOTAL_PARTS and size < 100 * 1024 * 1024:
            small_files.append((filename, size))

        with open(filepath, "rb") as f:
            header = f.read(6)
            if not header.startswith(RAR_MAGIC):
                bad_header.append(filename)

    print(f"Found {TOTAL_PARTS - len(missing)}/{TOTAL_PARTS} parts ({total_bytes / (1024**3):.2f} GB total)")

    if missing:
        print("\nMissing parts:")
        for m in missing:
            print(f"  - {m}")

    if small_files:
        print("\nTruncated/small parts:")
        for name, sz in small_files:
            print(f"  - {name} ({sz:,} bytes)")

    if bad_header:
        print("\nInvalid RAR header (likely an HTML error page saved as .rar):")
        for b in bad_header:
            print(f"  - {b}")

    if missing or small_files or bad_header:
        print("\nFix the issues above (delete bad files and re-run DL.py) before extracting.")
        return

    extractor = find_extractor()
    part1 = os.path.join(OUTPUT_DIR, f"{PREFIX}01.rar")

    if extractor:
        print(f"\nRunning full CRC test with {extractor}...")
        result = subprocess.run([extractor, "t", part1])
        if result.returncode == 0:
            print("\nSUCCESS: All 76 parts verified with zero CRC errors.")
        else:
            print(f"\nFAILED: Extractor returned exit code {result.returncode}. Check output above for the corrupted part.")
    else:
        print("\nAll 76 files exist with valid RAR headers, but neither WinRAR nor 7-Zip was found to run a full CRC check.")

if __name__ == "__main__":
    main()