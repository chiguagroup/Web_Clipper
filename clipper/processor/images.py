import re
import hashlib
from pathlib import Path
from urllib.parse import urljoin, urlparse
import mimetypes

async def process_images(md_text, base_url, attach_dir: Path, page=None):
    if not md_text:
        return md_text

    img_pattern = re.compile(r'!\[([^\]]*)\]\(([^)]+)\)')
    
    matches = img_pattern.findall(md_text)
    if not matches:
        return md_text

    if not page:
        for alt, img_url_raw in set(matches):
            print(f"No page context, skipping image: {img_url_raw}")
        return md_text
        
    for alt, img_url_raw in set(matches):
        parts = img_url_raw.split(maxsplit=1)
        img_url = parts[0]
        title_part = f" {parts[1]}" if len(parts) > 1 else ""

        if img_url.startswith('data:'):
            continue

        absolute_url = urljoin(base_url, img_url)
        
        try:
            async with page.context.request.fetch("GET", absolute_url) as response:
                if response.status == 200:
                    content = await response.body()
                    
                    ext = mimetypes.guess_extension(response.headers.get("content-type", ""))
                    if not ext:
                        path_ext = Path(urlparse(absolute_url).path).suffix
                        ext = path_ext if path_ext else '.png'
                        
                    url_hash = hashlib.md5(absolute_url.encode('utf-8')).hexdigest()
                    filename = f"{url_hash[:10]}{ext}"
                    
                    file_path = attach_dir / filename
                    
                    with open(file_path, "wb") as f:
                        f.write(content)
                        
                    new_md_url = f"Images/{filename}{title_part}"
                    md_text = md_text.replace(f"]({img_url_raw})", f"]({new_md_url})")
                    print(f"Downloaded image: {filename}")
                else:
                    print(f"Failed to download image {absolute_url} (Status: {response.status}), keeping original link")
        except Exception as e:
            print(f"Error downloading image {absolute_url}: {e}, keeping original link")

    return md_text
