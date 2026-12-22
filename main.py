# One egg, seriously upgraded.
import os

# Revised: trimmed under 180 chars, kept the technique front and centre.
LINE = ("Soft-scramble one egg in butter, spoon it over toast, crown with "
        "chilli crisp and a squeeze of lemon: custardy, spicy, bright — "
        "a hotel breakfast from a single egg.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
