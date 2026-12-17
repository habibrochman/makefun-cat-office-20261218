"""Cat's Out-of-Office.

Chosen line: the cat denied the human's vacation request, she left
anyway, and incoming email becomes evidence — with bribes payable in
treats before the disciplinary hearing. Fresh versus the saturated
sat-on/knocked-off-desk/nap/3 a.m./treat-bag field sample.
"""

import os

LINE = (
    "Auto-reply: I denied my human's vacation request, but she left anyway. "
    "Your email is now evidence; bribes may be submitted in treats before "
    "the disciplinary hearing."
)

assert 1 <= len(LINE) <= 200, len(LINE)
assert "\n" not in LINE and "\r" not in LINE
assert LINE.strip() == LINE and LINE.endswith("hearing.")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
