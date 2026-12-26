import os

ENTRY_TEXT = "Ho ho—oops! I mixed up two Timmys: one got your bike, you got his grandpa's dentures. Two billion names, one pair of glasses."


def write_entry(text=ENTRY_TEXT, out_dir=None):
    out_dir = out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return os.path.join(out_dir, "entry.txt")


if __name__ == "__main__":
    write_entry()
