import asyncio
from clipper.core.browser import BrowserManager
from clipper.core.pipeline import Pipeline

from clipper.adapters.generic import GenericAdapter
from clipper.adapters.wechat import WechatAdapter
from clipper.adapters.zhihu import ZhihuAdapter
from clipper.adapters.twitter import TwitterAdapter
from clipper.extractor.readability_extractor import ReadabilityExtractor
from clipper.extractor.trafilatura_extractor import TrafilaturaExtractor

from clipper.processor.cleaner import clean_html
from clipper.processor.markdown import to_markdown
from clipper.processor.images import process_images

from clipper.storage.obsidian import ObsidianStorage

import os

def get_urls():
    links_file = "links.txt"
    if not os.path.exists(links_file):
        print(f"Warning: '{links_file}' not found. Please create it in the root directory and add some URLs.")
        return []
    
    with open(links_file, "r", encoding="utf-8-sig") as f:
        return [line.strip().strip('\ufeff') for line in f if line.strip()]

async def main():
    pipeline = Pipeline(
        adapters=[ZhihuAdapter(), TwitterAdapter(), WechatAdapter(), GenericAdapter()],
        extractors=[ReadabilityExtractor(), TrafilaturaExtractor()],
        processors={
            "clean": clean_html,
            "md": to_markdown,
            "images": process_images
        },
        storage=ObsidianStorage("Clippings", "Attachment")
    )

    async with BrowserManager() as context_manager:
        urls = get_urls()
        if not urls:
            return

        for url in urls:
            try:
                print(f"Clipping: {url}")
                page = await context_manager.new_page()
                await page.goto(url)
                await pipeline.run(page, url)
                await page.close()
            except Exception as e:
                print(f"Error processing {url}: {e}")

if __name__ == "__main__":
    asyncio.run(main())
