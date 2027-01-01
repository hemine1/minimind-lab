"""Build a portable printable Chinese project handbook without dependencies."""
from html import escape
import base64
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def inline(text):
    text = escape(text)

    def image(match):
        label, relative = match.groups()
        target = (ROOT / "docs" / relative).resolve()
        mime = {".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg"}.get(target.suffix.lower())
        if not target.is_relative_to(ROOT.resolve()) or not mime or not target.is_file():
            return label
        encoded = base64.b64encode(target.read_bytes()).decode("ascii")
        return f'<img alt="{label}" src="data:{mime};base64,{encoded}">'

    text = re.sub(r"!\[([^]]*)\]\(([^)]+)\)", image, text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)

    def link(match):
        label, url = match.groups()
        url = url.removeprefix("&lt;").removesuffix("&gt;")
        if not (url.startswith(("https://", "http://", "#", "../")) or re.fullmatch(r"[a-zA-Z0-9_./#-]+", url)):
            return label
        return f'<a href="{url}">{label}</a>'
    return re.sub(r"\[([^]]+)\]\(([^)]+)\)", link, text)


def markdown(source):
    lines = source.splitlines()
    output, paragraph, index = [], [], 0

    def flush():
        if paragraph:
            output.append("<p>" + inline(" ".join(paragraph)) + "</p>")
            paragraph.clear()

    while index < len(lines):
        line = lines[index]
        if line.startswith("```"):
            flush()
            index += 1
            code = []
            while index < len(lines) and not lines[index].startswith("```"):
                code.append(lines[index])
                index += 1
            output.append("<pre><code>" + escape("\n".join(code)) + "</code></pre>")
        elif line.startswith("|") and index + 1 < len(lines) and re.match(r"^\|[ :|-]+\|$", lines[index + 1]):
            flush()
            rows = []
            while index < len(lines) and lines[index].startswith("|"):
                rows.append([cell.strip() for cell in lines[index].strip().strip("|").split("|")])
                index += 1
            output.append('<div class="table-scroll"><table><thead><tr>' + "".join("<th>" + inline(c) + "</th>" for c in rows[0]) + "</tr></thead><tbody>" + "".join("<tr>" + "".join("<td>" + inline(c) + "</td>" for c in row) + "</tr>" for row in rows[2:]) + "</tbody></table></div>")
            continue
        elif re.match(r"^#{1,6} ", line):
            flush()
            hashes, title = line.split(" ", 1)
            level = min(len(hashes) + 1, 6)
            output.append(f"<h{level}>" + inline(title) + f"</h{level}>")
        elif re.match(r"^(- |[0-9]+\. )", line):
            flush()
            ordered = bool(re.match(r"^[0-9]+\. ", line))
            tag = "ol" if ordered else "ul"
            items = []
            pattern = r"^[0-9]+\. " if ordered else r"^- "
            while index < len(lines) and re.match(pattern, lines[index]):
                items.append("<li>" + inline(re.sub(pattern, "", lines[index])) + "</li>")
                index += 1
            output.append(f"<{tag}>" + "".join(items) + f"</{tag}>")
            continue
        elif not line.strip() or line.strip() == "---":
            flush()
        elif line.startswith("> "):
            flush()
            output.append("<blockquote>" + inline(line[2:]) + "</blockquote>")
        else:
            paragraph.append(line)
        index += 1
    flush()
    return "\n".join(output)


def chapter_paths(directory):
    """Discover numbered chapters beyond chapter nine in numeric order."""
    return sorted((path for path in Path(directory).glob("*.md")
                   if re.fullmatch(r"[0-9]{2,}-.+\.md", path.name)),
                  key=lambda path: (int(path.name.split("-", 1)[0]), path.name))


def main():
    paths = chapter_paths(ROOT / "docs")
    if not paths:
        raise SystemExit("No project chapters found")
    sections, links = [], []
    for path in paths:
        source = path.read_text(encoding="utf-8-sig")
        title = source.splitlines()[0].lstrip("# ")
        links.append(f'<a href="#{path.stem}">{escape(title)}</a>')
        body = markdown(source)
        for other in paths:
            body = body.replace(f'href="{other.name}"', f'href="#{other.stem}"')
        sections.append(f'<section id="{path.stem}">{body}</section>')
    diagram = (ROOT / "docs" / "architecture.svg").read_text(encoding="utf-8-sig") if (ROOT / "docs" / "architecture.svg").exists() else ""
    html = '''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>MiniMind CSLab 项目全流程手册</title><style>
:root{color-scheme:light;--ink:#15243a;--muted:#526278;--line:#d9e1eb;--accent:#145d74}*{box-sizing:border-box}body{margin:0;color:var(--ink);background:#f1f4f8;font:16px/1.85 'Microsoft YaHei','PingFang SC',sans-serif}main{max-width:1100px;margin:auto;padding:64px;background:white}header{padding:0 0 36px;border-bottom:2px solid var(--ink)}.eyebrow{font:700 12px/1.4 sans-serif;letter-spacing:.16em;color:var(--accent)}h1{font-size:38px;line-height:1.4;letter-spacing:-1px}h2{font-size:29px;margin-top:3rem}h3{font-size:22px;margin-top:2rem}h4{font-size:18px}p,li{max-width:90ch}nav{display:grid;gap:10px;margin:30px 0;padding:24px 0;border-bottom:1px solid var(--line)}a{color:var(--accent);text-decoration-thickness:1px;text-underline-offset:3px}pre{background:#f0f3f6;padding:20px;overflow:auto;font-size:13px;line-height:1.65;white-space:pre-wrap;overflow-wrap:anywhere}code{font-family:Consolas,monospace;font-size:.88em}td code,li code{overflow-wrap:anywhere}table{width:100%;border-collapse:collapse;font-size:14px;line-height:1.7;margin:20px 0}th,td{border:1px solid var(--line);text-align:left;padding:11px 13px;vertical-align:top}th{background:#edf2f7}tbody tr:nth-child(even){background:#fafbfd}.table-scroll{overflow:auto}blockquote{margin-left:0;padding-left:18px;border-left:3px solid var(--line);color:var(--muted)}section{border-top:1px solid var(--line);padding-top:12px;margin-top:50px}svg{max-width:100%;height:auto}footer{margin-top:48px;border-top:1px solid var(--line);padding-top:24px;color:var(--muted);font-size:13px}@media(max-width:700px){main{padding:26px 20px}h1{font-size:30px}h2{font-size:25px}table{min-width:650px}}@media print{body{background:white;font-size:10pt;line-height:1.7}main{padding:0;max-width:none}nav{display:none}section{break-before:page;border-top:0;margin-top:0}h2,h3,h4{break-after:avoid}tr,pre{break-inside:avoid}a{color:inherit}pre{font-size:8pt}.table-scroll{overflow:visible}table{font-size:8pt}footer{font-size:8pt}@page{size:A4;margin:20mm}}
</style></head><body><main><header><p class="eyebrow">MINIMIND CSLAB / ENGINEERING PORTFOLIO</p><h1>MiniMind 领域适配项目全流程手册</h1><p>从原项目审查、数据与实现，到真实实验、复现验收和技术答辩。本手册由仓库中版本化 Markdown 章节生成，结果以原始预测和运行清单为依据。</p></header>'''
    html += "<nav>" + "".join(links) + "</nav>" + diagram + "".join(sections)
    html = html.replace("svg{max-width:100%", "img,svg{max-width:100%")
    html += '<footer>MiniMind 模型实现与基座权重归属上游项目。新增工程与小规模合成实验的能力范围详见正文。使用浏览器打印功能可导出本手册。</footer></main></body></html>\n'
    target = ROOT / "docs" / "handbook.html"
    target.write_text(html, encoding="utf-8", newline="\n")
    print(f"Built {target} with {len(paths)} chapters")


if __name__ == "__main__":
    main()
