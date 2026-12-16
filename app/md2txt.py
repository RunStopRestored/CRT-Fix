"""md2txt: turn the package's Markdown files into plain text (for people without a Markdown viewer).

The files here are simple: headings, paragraphs, lists, indented code, pipe tables, **bold**, *italic*, `code`
and [links](url). Tables become one wrapped line per row ("name - what it does"); everything else keeps its lines.
"""
import re
import textwrap

WIDTH = 100


def inline(text):
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1 (\2)", text)          # [text](url) -> text (url)
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)                          # **bold**
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"\1", text)   # *italic*
    return text.replace("`", "")


def table_cells(line):
    return [inline(c.strip()) for c in line.strip().strip("|").split("|")]


def convert(md):
    out, table, in_code = [], 0, False        # table: number of rows seen in the current table
    for raw in md.splitlines():
        line = raw.rstrip()
        if line.startswith("    ") and (in_code or not out or out[-1] == ""):      # indented code block
            in_code = True
            out.append(line)
            continue
        if line:
            in_code = False
        if line.lstrip().startswith("|"):
            cells = table_cells(line)
            table += 1
            if all(re.fullmatch(r":?-{3,}:?", c) or not c for c in cells):          # | --- | --- |
                continue
            if table == 1:
                continue                                                           # the header row (Setting | What it does)
            head, rest = cells[0], "; ".join(c for c in cells[1:] if c)
            out.extend(textwrap.wrap(f"{head} - {rest}" if rest else head, WIDTH, initial_indent="  ",
                                     subsequent_indent="      "))
            continue
        table = 0
        m = re.match(r"(#{1,6})\s+(.*)", line)
        if m:
            title = inline(m.group(2))
            if out and out[-1] != "":
                out.append("")
            out.append(title)
            out.append(("=" if len(m.group(1)) == 1 else "-") * len(title))
            continue
        out.append(inline(line))
    text = "\n".join(out)
    return re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"


def convert_file(src, dst, crlf=False):
    with open(src, encoding="utf-8") as f:
        text = convert(f.read())
    with open(dst, "w", encoding="utf-8", newline="\r\n" if crlf else "\n") as f:
        f.write(text)
