import os


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    line = "Missing standup — yesterday: fine; today: locked in the bathroom; blockers: the handle came off in my hand."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()

# Gate self-check: re-read the written entry and enforce the 1-180 character gate.
import os as _gate_os

_gate_dir = _gate_os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
_gate_path = _gate_os.path.join(_gate_dir, "entry.txt")
with open(_gate_path, encoding="utf-8") as _gate_file:
    _gate_text = _gate_file.read().rstrip()
assert 1 <= len(_gate_text) <= 180
