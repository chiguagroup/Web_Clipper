from .base import BaseAdapter

class WechatAdapter(BaseAdapter):
    def match(self, url):
        return 'mp.weixin.qq.com' in url

    async def preprocess(self, page):
        try:
            await page.wait_for_selector('#js_content', timeout=10000)
        except Exception:
            pass

        await page.evaluate('''() => {
            let realTitle = "";
            const titleEl = document.querySelector('h1#activity-name');
            if (titleEl && titleEl.innerText) {
                realTitle = titleEl.innerText.trim();
            } else {
                const metaTitle = document.querySelector('meta[property="og:title"]');
                if (metaTitle) {
                    realTitle = metaTitle.content.trim();
                }
            }
            if (realTitle) {
                document.title = realTitle;
            }

            const images = document.querySelectorAll('img[data-src]');
            images.forEach(img => {
                img.setAttribute('src', img.getAttribute('data-src'));
            });
        }''')

    async def extract(self, page):
        try:
            content = await page.locator('#js_content').inner_html()
            return content
        except Exception:
            return None
