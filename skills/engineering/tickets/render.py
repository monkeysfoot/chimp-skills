#!/usr/bin/env python3
"""Draw the tickets table for a terminal.

Reads a JSON array on stdin, one object per issue:
  {"number": 42, "title": "...", "closed": false, "status": "ready-for-agent, bug",
   "description": "one or two sentences"}
Prints a box-drawn table: one row per issue with #, Title, Closed (a tick when
closed) and Status, and
under it a row spanning all four columns with the description, wrapped to at
most two lines.

The table fills the user's terminal, less one space each side. An agent's
shell usually has no terminal of its own, so the width comes from the first
ancestor process that has one. Pass a number to set the terminal width
yourself.
"""

import json
import os
import shutil
import subprocess
import sys
import textwrap

# Claude Code indents a reply by two columns, and the user wants one space
# either side of the table.
GUTTER = 2
MARGIN = 1
FALLBACK = 100


def winsize(path):
    import fcntl
    import struct
    import termios

    fd = os.open(path, os.O_RDONLY | os.O_NOCTTY)
    try:
        rows, cols = struct.unpack("hh", fcntl.ioctl(fd, termios.TIOCGWINSZ, b"\0" * 4))
        return cols or None
    finally:
        os.close(fd)


def ancestor_ttys():
    """Terminal device paths of this process and its ancestors, nearest first."""
    pid = os.getpid()
    for _ in range(20):
        if pid <= 1:
            return
        if os.path.isdir("/proc"):  # Linux
            for n in (0, 1, 2):
                try:
                    target = os.readlink(f"/proc/{pid}/fd/{n}")
                except OSError:
                    continue
                if target.startswith("/dev/pts/") or target.startswith("/dev/tty"):
                    yield target
            try:
                with open(f"/proc/{pid}/stat") as f:
                    pid = int(f.read().rsplit(")", 1)[1].split()[1])
            except (OSError, ValueError, IndexError):
                return
        else:  # macOS and other BSDs
            try:
                out = subprocess.run(
                    ["ps", "-o", "tty=,ppid=", "-p", str(pid)],
                    capture_output=True, text=True, check=True,
                ).stdout.split()
            except (OSError, subprocess.CalledProcessError):
                return
            if len(out) != 2:
                return
            tty, ppid = out
            if tty not in ("?", "??", "-"):
                yield tty if tty.startswith("/dev/") else f"/dev/{tty}"
            pid = int(ppid)


def terminal_width():
    if sys.stdout.isatty():
        return shutil.get_terminal_size().columns
    for path in ancestor_ttys():
        try:
            cols = winsize(path)
        except (OSError, ImportError):
            continue
        if cols:
            return cols
    env = os.environ.get("COLUMNS", "")
    return int(env) if env.isdigit() else FALLBACK


def fit(text, width):
    text = " ".join(str(text).split())
    return text if len(text) <= width else text[: max(width - 3, 0)] + "..."


def main():
    cols = int(sys.argv[1]) if len(sys.argv) > 1 else terminal_width()
    total = max(cols - GUTTER - 2 * MARGIN, 40)
    issues = json.load(sys.stdin)
    if not issues:
        return

    rows = [
        (f"#{i['number']}", i.get("title", ""), "✓" if i.get("closed") else "", i.get("status", ""))
        for i in issues
    ]
    heads = ("#", "Title", "Closed", "Status")
    w_num = max(len(h) for h in [heads[0]] + [r[0] for r in rows])
    w_closed = len(heads[2])
    w_stat = min(max(len(h) for h in [heads[3]] + [r[3] for r in rows]), 32)
    # 4 columns: 5 borders plus one space of padding each side of every cell.
    w_title = max(total - (w_num + w_closed + w_stat) - 5 - 8, 10)
    widths = (w_num, w_title, w_closed, w_stat)
    inner = sum(widths) + 2 * 4 + 3  # between the outer borders: cells, their padding, 3 inner borders

    def rule(left, mid, right, joined=True, below_joined=True):
        if joined and below_joined:
            sep = mid
        elif joined:
            sep = "┴"
        elif below_joined:
            sep = "┬"
        else:
            sep = "─"
        return left + sep.join("─" * (w + 2) for w in widths) + right

    def line(cells, head=False):
        out = []
        for n, (c, w) in enumerate(zip(cells, widths)):
            c = fit(c, w)
            out.append(f" {c:^{w}} " if n == 2 and not head else f" {c:<{w}} ")
        return "│" + "│".join(out) + "│"

    out = [rule("┌", "┬", "┐"), line(heads, head=True), rule("├", "┼", "┤")]
    for n, (row, issue) in enumerate(zip(rows, issues)):
        out.append(line(row))
        out.append(rule("├", "", "┤", joined=True, below_joined=False))
        desc = " ".join(str(issue.get("description") or "(no description)").split())
        wrapped = textwrap.wrap(desc, inner - 2) or [""]
        if len(wrapped) > 2:
            wrapped = [wrapped[0], fit(" ".join(wrapped[1:]), inner - 2)]
        for text in wrapped:
            out.append(f"│ {text:<{inner - 2}} │")
        last = n == len(rows) - 1
        out.append(rule("└", "", "┘", False, False) if last else rule("├", "", "┤", False, True))
    pad = " " * MARGIN
    print("\n".join(pad + line + pad for line in out))


if __name__ == "__main__":
    main()
