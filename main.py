import os


def main():
    # Sent to 47 people: copy the cat picture out exactly as-is.
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "cat.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(source, "rb") as src:
        data = src.read()
    with open(os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png"), "wb") as dst:
        dst.write(data)


if __name__ == "__main__":
    main()
