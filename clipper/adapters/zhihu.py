from .base import BaseAdapter

class ZhihuAdapter(BaseAdapter):
    def match(self, url):
        return 'zhihu.com' in url

    async def preprocess(self, page):
        try:
            await page.wait_for_selector('.RichText', timeout=10000)
        except Exception:
            pass
        
        await page.evaluate('''() => {
            const buttons = document.querySelectorAll('.ContentItem-more');
            buttons.forEach(btn => btn.click());
            
            const images = document.querySelectorAll('img[data-actualsrc], img[data-original]');
            images.forEach(img => {
                const realSrc = img.getAttribute('data-actualsrc') || img.getAttribute('data-original');
                if (realSrc) {
                    img.setAttribute('src', realSrc);
                }
            });
            
            const overlays = document.querySelectorAll('.Modal-wrapper, .SignFlowModal, .AppHeader');
            overlays.forEach(el => el.remove());
            
            let realTitle = "";
            const titleEl = document.querySelector('.QuestionHeader-title, .Post-Title');
            if (titleEl && titleEl.innerText) {
                realTitle = titleEl.innerText.trim();
            } else {
                const metaTitle = document.querySelector('meta[property="og:title"]');
                if (metaTitle) realTitle = metaTitle.content.trim();
            }
            if (realTitle) document.title = realTitle;
        }''')

    async def extract(self, page):
        try:
            if 'zhuanlan.zhihu.com' in page.url:
                content = await page.locator('.Post-RichTextContainer').inner_html()
                return content
            else:
                return None
        except Exception:
            return None
