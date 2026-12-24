import os

ENTRY = (
    "I didn't lose your call; I traded it at 2:13 a.m. for one quiet "
    "minute without the smart fridge asking about oat milk."
)


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
