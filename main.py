import os

ENTRY = "Just one more — a welfare check on my last dependency's maintainer; he hasn't committed since 2019 and his 847 transitive children in node_modules are worried sick."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
