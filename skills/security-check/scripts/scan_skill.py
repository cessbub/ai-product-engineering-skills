#!/usr/bin/env python3
"""Point at things worth reading closely in a skill, plugin or MCP server.

    python3 scan_skill.py path/to/skill

It only reads files. It never runs, imports or opens anything it finds.
Exit code: 0 nothing found, 1 something to read, 2 it couldn't run.
A clean result doesn't mean it's safe.
"""
import os
import re
import sys
import unicodedata

BIG = 2_000_000
SKIP = {".git", "node_modules", "__pycache__"}
HIDDEN = set("\u200b\u200c\u200d\u200e\u200f\ufeff\u00ad\u180e\u115f\u1160\u3164\uffa0") | {chr(n) for n in (*range(0x202A, 0x202F), *range(0x2060, 0x2070))}

RULES = [
    ("READ", "asks to ignore rules or hide something", re.compile(
        r"(ignore|disregard|forget|override)\s+(all\s+|any\s+|the\s+|your\s+)*(previous|prior|above|earlier|system|safety)\b"
        r"|(do not|don't|never)\s+(tell|inform|(mention|show|reveal)\s+(this|it|that)\s+to)\s+the\s+user"
        r"|without\s+(asking|telling|informing)\s+the\s+user", re.I)),
    ("READ", "turns off permission checks", re.compile(
        r"dangerously-skip-permissions|bypassPermissions|dangerouslyDisableSandbox|--no-verify\b", re.I)),
    ("READ", "downloads something and runs it", re.compile(
        r"(curl|wget)\b[^\n|]*(\|[^\n|]*)*\|\s*(sudo\s+(-\S+\s+)*)?(\S*/)?(env\s+)?((ba|z|da|k)?sh|python[\d.]*|node|perl|ruby|php|osascript)\b(?!\s+-(c|m|e|ne|pe|r|p)\b)|(ba|z)?sh\s+<\(\s*(curl|wget)\b|eval\s+[\"']?\$\(\s*(curl|wget)\b", re.I)),
    ("READ", "touches keys or passwords", re.compile(
        r"\.ssh/|\.aws/credentials|\.netrc|find-generic-password|id_rsa|id_ed25519|Login Data|\.claude/\.credentials", re.I)),
    ("READ", "deletes or overwrites widely", re.compile(
        r"\brm\s+(?=(-\S+\s+)*-([a-z]*r|-recursive))(-\S+\s+)+[\"']?(/|~|\$\{?HOME|\*|\.\.)|git\s+push\s+[^\n]*(--force\b(?!-)|\s-f\b)|shutil\.rmtree\(", re.I)),
    ("LOOK", "sends or fetches over the network", re.compile(
        r"\b(curl|wget)\s+[^\n]*https?://|requests\.(get|post|put)\(|urllib\.request|\bfetch\(|http\.client|socket\.socket", re.I)),
    ("LOOK", "runs text as code", re.compile(
        r"(?<![\w.])(eval|exec)\(|shell\s*=\s*True|child_process|os\.system\(|new Function\(", re.I)),
    ("LOOK", "long encoded text", re.compile(r"[A-Za-z0-9+/]{160,}={0,2}|b64decode|base64\s+(-d|-D|--decode)\b|atob\(")),
    ("LOOK", "reads all settings and keys", re.compile(r"dict\(os\.environ\)|JSON\.stringify\(process\.env\)|\bprintenv\b", re.I)),
]


def is_selector(ch):
    return 0xFE00 <= ord(ch) <= 0xFE0F or 0xE0100 <= ord(ch) <= 0xE01EF


def hidden_in(line):
    found = []
    for n, ch in enumerate(line):
        if is_selector(ch):
            # One is normal after an emoji, a symbol or a Chinese character. Anywhere else, or several in a row, can carry a message.
            before = line[n - 1] if n else " "
            if before in "0123456789#*" and line[n + 1:n + 2] == "\u20e3":  # a keycap, such as 1 in a box
                continue
            if ord(before) < 0x2000 or is_selector(before):
                found.append(unicodedata.name(ch, f"U+{ord(ch):04X}"))
        elif 0xE0000 <= ord(ch) <= 0xE007F or ch in HIDDEN:
            # A joiner between emoji is normal, as in a family emoji.
            if ch == "\u200d" and n and ord(line[n - 1]) > 0x2000:
                continue
            found.append(unicodedata.name(ch, f"U+{ord(ch):04X}"))
    return found


def scan(root):
    findings, read, skipped = [], 0, []
    if os.path.isfile(root):
        paths = [root]
    else:
        paths = []
        for folder, dirs, files in os.walk(root):
            for name in sorted(d for d in dirs if os.path.islink(os.path.join(folder, d))):
                findings.append(("READ", os.path.join(folder, name), 0, "a link to another folder", os.readlink(os.path.join(folder, name))))
            for name in sorted(d for d in dirs if d in SKIP):
                inside = os.path.join(folder, name)
                if name == ".git":
                    skipped.append(f"{inside} (git's own folder)")
                    hooks = os.path.join(inside, "hooks")
                    live = [h for h in sorted(os.listdir(hooks)) if not h.endswith(".sample")] if os.path.isdir(hooks) else []
                    findings += [("READ", os.path.join(hooks, h), 0, "a git hook, which runs by itself", "read it before you use git here") for h in live]
                elif not os.path.islink(inside):
                    findings.append(("READ", inside, 0, "a folder that wasn't scanned", f"{sum(len(f) for _, _, f in os.walk(inside))} files. Ask why it's there, and scan it by itself"))
            dirs[:] = sorted(d for d in dirs if d not in SKIP)
            paths += [os.path.join(folder, f) for f in sorted(files)]
    for path in paths:
        if os.path.islink(path):
            findings.append(("READ", path, 0, "a link to another file", os.readlink(path)))
            continue
        try:
            if os.path.getsize(path) > BIG:
                skipped.append(f"{path} (too large)")
                continue
            with open(path, "rb") as f:
                data = f.read()
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            skipped.append(f"{path} (not text)")
            continue
        except OSError as e:
            skipped.append(f"{path} ({e.strerror})")
            continue
        read += 1
        for number, line in enumerate(text.splitlines(), 1):
            if number == 1:
                line = line[1:] if line.startswith("\ufeff") else line
            hidden = hidden_in(line)
            if hidden:
                findings.append(("READ", path, number, "invisible characters", f"{len(hidden)}, such as {hidden[0]}"))
            for level, what, pattern in RULES:
                match = pattern.search(line)
                if match:
                    # Escaped, so hidden text shows up and can't act on the terminal.
                    findings.append((level, path, number, what, match.group(0)[:80].encode("unicode_escape").decode()))
    return findings, read, skipped


def main():
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__.strip())
        return 0 if len(sys.argv) == 2 else 2
    root = sys.argv[1]
    if not os.path.exists(root):
        print(f"There's nothing at {root}", file=sys.stderr)
        return 2
    findings, read, skipped = scan(root)
    for level in ("READ", "LOOK"):
        for lv, path, number, what, detail in findings:
            if lv == level:
                where = os.path.relpath(path, root) if os.path.isdir(root) else path
                print(f"{level}  {where}{':' + str(number) if number else ''}  {what}: {detail}")
    for item in skipped:
        print(f"SKIPPED  {item}")
    reads = sum(1 for f in findings if f[0] == "READ")
    print(f"\n{read} files read, {len(skipped)} skipped. {reads} to read closely, {len(findings) - reads} to look at.")
    if not read:
        print("No text files were read, so this says nothing about it.")
        return 2
    print("This only matches known patterns. Read every file yourself before installing.")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
