import os

ENTRY = "I flipped the kill-switch flag at 02:47 and the payment queue has been retrying the same 3,814 failed charges ever since, politely."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
