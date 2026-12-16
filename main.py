import os
import shutil


def checked_source(path):
    with open(path, "rb") as handle:
        text = handle.read().decode("utf-8")
    if not 1 <= len(text) <= 200 or not text.strip():
        raise ValueError("entry.txt must be 1-200 characters and not blank")
    if len(text.strip().splitlines()) != 1:
        raise ValueError("entry.txt must contain exactly one line")
    return path


def output_directory():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return configured or "/output"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = checked_source(os.path.join(here, "entry.txt"))
    output_dir = output_directory()
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.txt")
    shutil.copyfile(source, destination)
    return destination


if __name__ == "__main__":
    main()
