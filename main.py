import os

LINE = "September 2027: a dozen eggs costs more than I make in an hour, and my kid asks, \"Dad \u2014 are we poor now, or just early?\""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
