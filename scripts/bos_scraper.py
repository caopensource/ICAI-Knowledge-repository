import urllib.request
from html.parser import HTMLParser
import os

class LinkExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            for name, value in attrs:
                if name == "href" and value:
                    self.links.append(value)

def download_file(url, download_dir):
    try:
        if not url.startswith('http'):
            return None
                
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        filename = os.path.join(download_dir, url.split('/')[-1].split('?')[0])
        
        if not filename.endswith('.pdf'):
            return None
            
        print(f"Downloading: {url}")
        with urllib.request.urlopen(req) as response:
            with open(filename, 'wb') as f:
                f.write(response.read())
        print(f"Saved to {filename}")
        return filename
    except Exception as e:
        print(f"Failed to download {url}: {e}")
        return None

def scrape_and_download():
    # Target the actual NSET study material index page
    url = "https://www.icai.org/post/e-resources-study-material-nset"
    download_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), '02_Students', 'BOS_Downloads')
    os.makedirs(download_dir, exist_ok=True)
    
    print(f"Scraping {url} for resources...")
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    
    downloaded_files = []
    try:
        with urllib.request.urlopen(req) as response:
            html = response.read().decode('utf-8')
            parser = LinkExtractor()
            parser.feed(html)
            
            for link in parser.links:
                if link.endswith('.pdf'):
                    res = download_file(link, download_dir)
                    if res:
                        downloaded_files.append((link, res))
                        
    except Exception as e:
        print("Error scraping:", e)
        
    print(f"\nCompleted! Downloaded {len(downloaded_files)} files.")
    return downloaded_files

if __name__ == "__main__":
    scrape_and_download()
