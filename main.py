"""Pitch a Game in One Line: Last Light Postman, letters in a drowning city."""
import os, sys
ENTRY = "Last Light Postman: deliver letters through a drowning city, deciding which street stays dry long enough to read them."
MAX_LEN = 140
TITLE_PREFIX, CLOSING = "Last Light Postman:", "read them."
SUBJECT_WORDS = ("drowning city",)
EXPECTED = (ENTRY + "\n").encode("utf-8")
def reject(message):
    print(f"rejected: {message}", file=sys.stderr)
    raise SystemExit(1)
def validate_shape(line):
    if line.strip() == "": reject("pitch is blank")
    if len(line) > MAX_LEN: reject(f"pitch runs past {MAX_LEN} characters")
    if any(ord(ch) < 32 for ch in line): reject("pitch carries a control character")
    try: line.encode("utf-8")
    except UnicodeEncodeError: reject("pitch is not encodable as UTF-8")
def validate_subject(line):
    if not line.startswith(TITLE_PREFIX): reject("pitch must name the game")
    if any(w not in line for w in SUBJECT_WORDS): reject("pitch must keep the drowning city")
def validate_punchline(line):
    if "deciding which street" not in line: reject("pitch must keep the player's choice")
    if not line.endswith(CLOSING): reject("pitch must land on reading the letters")
def check_entry(line):
    validate_shape(line); validate_subject(line); validate_punchline(line)
def emit(path):
    with open(path, "wb") as fh:
        fh.write(EXPECTED)
def confirm(path):
    with open(path, "rb") as fh:
        if fh.read() != EXPECTED:
            reject("written bytes differ from entry")
def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    emit(path)
    confirm(path)
if __name__ == "__main__":
    main()
