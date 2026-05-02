class Pipeline:
    def __init__(self, adapters, extractors, processors, storage):
        self.adapters = adapters
        self.extractors = extractors
        self.processors = processors
        self.storage = storage

    def pick_adapter(self, url):
        for a in self.adapters:
            if a.match(url):
                return a
        return None

    async def run(self, page, url):
        adapter = self.pick_adapter(url)

        html = None
        if adapter:
            await adapter.preprocess(page)
            html = await adapter.extract(page)

        if not html:
            for ext in self.extractors:
                html = await ext.extract(page, url)
                if html:
                    break

        html = self.processors.get('clean', lambda x: x)(html)
        md = self.processors.get('md', lambda x: x)(html)

        if 'images' in self.processors:
            md = await self.processors['images'](md, url, self.storage.attach, page)

        meta_js = '''() => {
            const getMeta = (name, property) => {
                let el = document.querySelector(`meta[name="${name}"], meta[property="${property}"]`);
                return el ? el.content.trim() : "";
            };
            
            let author = getMeta("author", "article:author");
            if (!author) {
                let wechatAuthor = document.querySelector('.rich_media_meta_nickname, #js_name');
                if (wechatAuthor) author = wechatAuthor.innerText.trim();
            }
            
            let published = getMeta("article:published_time", "og:published_time");
            if (!published) {
                let wechatTime = document.querySelector('#publish_time');
                if (wechatTime) published = wechatTime.innerText.trim();
            }
            
            return {
                description: getMeta("description", "og:description"),
                author: author,
                published: published
            };
        }'''
        
        metadata = await page.evaluate(meta_js)
        title = await page.title()
        
        self.storage.save(title, md, url, metadata)
