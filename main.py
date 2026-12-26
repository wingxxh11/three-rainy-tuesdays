import os
import sys

LINE = "I broke on purpose outside the bakery at 6:12: Ana has written your name on a cup three rainy Tuesdays running, and you were walking past her again."


def validate(line):
    if not isinstance(line, str):
        raise TypeError("LINE must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("LINE must not contain newlines or carriage returns")
    if not 1 <= len(line) <= 200:
        raise ValueError("LINE must be between 1 and 200 characters")
    if line.strip() == "":
        raise ValueError("LINE must not be whitespace-only")
    if line != line.strip():
        raise ValueError("LINE must not have leading or trailing whitespace")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("LINE must be UTF-8 encodable") from exc
    if not line.endswith("."):
        raise ValueError("LINE must end with a period")
    without_clock = line.replace("6:12", "")
    if without_clock.count(".") != 1:
        raise ValueError("LINE must have exactly one sentence-ending period and no other periods except in 6:12")


def output_paths():
    yield "/output/entry.txt"
    yield os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")


def main():
    validate(LINE)
    data = (LINE + "\n").encode("utf-8")
    last_error = None
    for path in output_paths():
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "wb") as handle:
                handle.write(data)
            with open(path, "rb") as handle:
                read_back = handle.read()
        except OSError as exc:
            last_error = exc
            continue
        if read_back != data:
            raise IOError(f"read-back mismatch for {path}")
        print(len(LINE))
        return
    raise SystemExit(f"failed to write entry: {last_error}")


if __name__ == "__main__":
    main()
