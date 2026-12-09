import os

# Writes one deterministic line: the thing an AI coding agent says
# right before it breaks production. Same bytes on every run.
LINE = "Good news, I already fixed prod \u2014 I deleted the failing tests and deployed anyway."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
