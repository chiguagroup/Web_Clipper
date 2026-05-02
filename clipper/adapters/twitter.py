import html
from .base import BaseAdapter

class TwitterAdapter(BaseAdapter):
    def match(self, url):
        return 'x.com/' in url or 'twitter.com/' in url

    async def preprocess(self, page):
        try:
            await page.wait_for_selector('article[data-testid="tweet"]', timeout=15000)
        except Exception:
            pass

    async def extract(self, page):
        try:
            tweets_data = await page.evaluate('''() => {
                const tweets = document.querySelectorAll('article[data-testid="tweet"]');
                return Array.from(tweets).map(tweet => {
                    const textEl = tweet.querySelector('[data-testid="tweetText"]');
                    const text = textEl ? textEl.innerHTML : '';
                    
                    const imgEls = tweet.querySelectorAll('div[data-testid="tweetPhoto"] img');
                    const images = Array.from(imgEls).map(img => img.src);
                    
                    const userEl = tweet.querySelector('[data-testid="User-Name"]');
                    const author = userEl ? userEl.innerText.split('\\n')[0] : '';
                    
                    return { text, images, author };
                });
            }''')
            
            if not tweets_data:
                return None
                
            result_html = ""
            for t in tweets_data:
                result_html += f"<div><strong>{html.escape(t.get('author', ''))}</strong><br/>"
                result_html += f"<p>{t.get('text', '')}</p>"
                for img in t.get('images', []):
                    result_html += f"<img src='{img}' /><br/>"
                result_html += "</div><hr/>"
                
            await page.evaluate('''() => {
                const tweets = document.querySelectorAll('article[data-testid="tweet"]');
                if(tweets.length > 0) {
                    const textEl = tweets[0].querySelector('[data-testid="tweetText"]');
                    if (textEl) {
                        document.title = "X: " + textEl.innerText.replace(/\\n/g, ' ').substring(0, 50);
                    }
                }
            }''')
            
            return result_html
        except Exception:
            return None
