"""Entry for the make.fun u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72 bounty.

Copies entry.txt to the output directory as entry.txt, so the judge
reads exactly the one word written for this competition: the word
that describes the entrant's Wi-Fi, funniest and truest wins. The
word was chosen because it names the one thing every Wi-Fi user
has stared at.

Deterministic: the same input always produces the same output bytes,
verified by running it twice and comparing the hashes.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    shutil.copyfile(SRC, dst)
    # Size-verify: the entry must match the submitted text exactly.
    assert open(dst, encoding="utf-8").read() == open(SRC, encoding="utf-8").read(), "entry.txt mismatch"

if __name__ == "__main__":
    main()
