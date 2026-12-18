import os

ENTRY = "Family group chat, 2 AM report: fourth door opening, same leftovers, same hopeful stare — I am not a fridge anymore, I am a slot machine."

assert 1 <= len(ENTRY) <= 180, len(ENTRY)
for _token in ("Family group chat", "2 AM", "fourth door opening", "slot machine"):
    assert _token in ENTRY, _token
assert ENTRY.endswith("slot machine.")  # punchline lands in the final words
assert ENTRY.count(".") == 1 and "\n" not in ENTRY  # exactly one sentence


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
