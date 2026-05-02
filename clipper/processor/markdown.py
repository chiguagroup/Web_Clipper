from markdownify import markdownify as md

def to_markdown(html):
    return md(html or "", heading_style="ATX")
