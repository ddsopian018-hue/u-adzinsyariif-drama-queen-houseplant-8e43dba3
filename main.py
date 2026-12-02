import os

# The line stakes the plant's claim on betrayal, not thirst: forty-seven
# days of drought while the owner waters a plastic fern, ending in divorce.
LINE = "Day forty-seven without water, and you still water the plastic fern — I am filing for divorce and taking the sunlight with me."

def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
