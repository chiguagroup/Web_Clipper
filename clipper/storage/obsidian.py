import re
from pathlib import Path

class ObsidianStorage:
    def __init__(self, root, attach):
        self.root = Path(root)
        self.attach = Path(attach)
        self.root.mkdir(parents=True, exist_ok=True)
        self.attach.mkdir(parents=True, exist_ok=True)

    def save(self, title, content, source, metadata=None):
        if metadata is None:
            metadata = {}
            
        normalized_title = title.replace('\\n', '\n')
        lines = [line.strip() for line in normalized_title.splitlines() if line.strip()]
        safe_title = lines[0] if lines else "Untitled"
        
        safe_title = re.sub(r'[<>:"/\\|?*\x00-\x1f]', '_', safe_title)
        
        safe_title = safe_title[:150]
        safe_title = safe_title.strip(' ._')
        
        if not safe_title:
            safe_title = "Untitled"
            
        path = self.root / f"{safe_title}.md"
        counter = 1
        while path.exists():
            path = self.root / f"{safe_title}_{counter}.md"
            counter += 1

        import datetime
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        clean_title = title.replace('"', '\\"').replace('\n', ' ')
        clean_desc = metadata.get('description', '').replace('"', '\\"').replace('\n', ' ')
        
        yaml_lines = [
            "---",
            f"title: \"{clean_title}\"",
            f"source: {source}",
            f"author: \"{metadata.get('author', '')}\"",
            f"published: \"{metadata.get('published', '')}\"",
            f"created: {now}",
            f"description: \"{clean_desc}\"",
            "tags: []",
            "---"
        ]
        frontmatter = "\n".join(yaml_lines)
            
        author_str = metadata.get('author', '')
        published_str = metadata.get('published', '')
        
        meta_body = []
        if author_str:
            meta_body.append(f"**Author:** {author_str}")
        if published_str:
            meta_body.append(f"**Published:** {published_str}")
            
        meta_text = " | ".join(meta_body)
        if meta_text:
            meta_text = f"\n\n> {meta_text}"
            
        with open(path, "w", encoding="utf-8") as f:
            f.write(f"{frontmatter}\n\n# {lines[0] if lines else 'Untitled'}{meta_text}\n\n{content}")
