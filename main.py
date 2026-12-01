import os

LINE = "This catch block swallows the exception, logs nothing, and returns success — the only thing it catches is the on-call engineer at 3 a.m."


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
