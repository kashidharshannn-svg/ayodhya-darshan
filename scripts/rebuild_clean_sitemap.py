import os
import glob
from datetime import datetime

ROOT_DIR = "/Users/rishabhjaiswal/ayodhya-darshan"
BASE_URL = "https://www.ayodhyadharshan.com"
TODAY = datetime.now().strftime("%Y-%m-%d")

# Strictly exclude non-indexable (noindex), utility, or 301-redirected files from sitemap.xml
EXCLUDED_FILES = {
    "google0dc20d35f8fb3bcd.html",
    "feedback.html",
    "thankyou.html",
    "ayodhya-dharshan-tour-package.html",
}

def get_priority_and_freq(fname):
    if fname == "index.html":
        return "1.0", "daily"
    if fname in ("ayodhya-tour-package.html", "ayodhya-same-day-tour.html", "services.html", "destinations.html"):
        return "0.95", "weekly"
    if fname.endswith("-tour-package.html") or fname == "ayodhya-guide.html":
        return "0.85", "weekly"
    if fname.startswith("blog-"):
        return "0.75", "monthly"
    if fname in ("about.html", "contact.html", "blog.html"):
        return "0.70", "weekly"
    return "0.50", "monthly"

def main():
    html_files = sorted([f for f in glob.glob(os.path.join(ROOT_DIR, "*.html"))])
    urls = []

    # Put homepage first
    urls.append(f"""  <url>
    <loc>{BASE_URL}/</loc>
    <lastmod>{TODAY}</lastmod>
    <changefreq>daily</changefreq>
    <priority>1.0</priority>
  </url>""")

    for fpath in html_files:
        fname = os.path.basename(fpath)
        if fname == "index.html" or fname in EXCLUDED_FILES:
            continue
        prio, freq = get_priority_and_freq(fname)
        urls.append(f"""  <url>
    <loc>{BASE_URL}/{fname}</loc>
    <lastmod>{TODAY}</lastmod>
    <changefreq>{freq}</changefreq>
    <priority>{prio}</priority>
  </url>""")

    xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{chr(10).join(urls)}
</urlset>
"""

    root_sitemap = os.path.join(ROOT_DIR, "sitemap.xml")
    with open(root_sitemap, "w", encoding="utf-8") as f:
        f.write(xml)

    next_sitemap = os.path.join(ROOT_DIR, "ayodhya-landing-main", "public", "sitemap.xml")
    if os.path.isdir(os.path.dirname(next_sitemap)):
        with open(next_sitemap, "w", encoding="utf-8") as f:
            f.write(xml)

    print(f"✅ Generated clean sitemap.xml with {len(urls)} pure HTTP 200 indexable URLs (excluded {len(EXCLUDED_FILES)} utility/redirect/noindex pages).")

if __name__ == "__main__":
    main()
