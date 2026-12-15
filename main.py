# -*- coding: utf-8 -*-
import os

LINE = "My smart fridge locked the kitchen door because it judged my breakfast cereal as a cry for help."


def main():
    content = LINE + "\n"
    if not (1 <= len(content) <= 200 and content.strip()) or content.count(chr(10)) != 1:
        raise ValueError("Invalid content")
    if content.count("\n") != 1 or content.endswith("\n\n"):
        raise ValueError("Must contain exactly one line")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass

    print(path)
    print(len(content))


if __name__ == "__main__":
    main()
