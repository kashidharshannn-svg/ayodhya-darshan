import os
import re
import json
import glob
from html import unescape

ROOT_DIR = "/Users/rishabhjaiswal/ayodhya-darshan"

# 1. Exact pixel dimensions for assets missing HTML attributes
IMAGE_DIMS = {
    "assets/destinations/ram-mandir.webp": (800, 468),
    "assets/destinations/ganga-aarti.webp": (800, 533),
    "assets/destinations/triveni-sangam.webp": (800, 600),
    "assets/destinations/kashi-temple.webp": (212, 250),
    "assets/destinations/mandakini-river.webp": (800, 600),
    "assets/destinations/prem-mandir.webp": (800, 540),
    "assets/reviews/ayodhya-night.jpg": (940, 1200),
    "assets/reviews/group-varanasi.jpg": (1280, 720),
    "assets/reviews/sangam-family.jpg": (1200, 1198),
    "assets/vindhyachal.webp": (700, 495),
}

# 2. Replace dead external domain book.ayodhyadharshan.com with canonical money URLs
DEAD_LINK_MAP = {
    "blog-ayodhya-dharshan-tour-package.html": "https://www.ayodhyadharshan.com/ayodhya-tour-package.html",
    "blog-ayodhya-varanasi-tour-package.html": "https://www.ayodhyadharshan.com/ayodhya-varanasi-tour-package.html",
    "blog-ayodhya-prayagraj-varanasi-tour-package.html": "https://www.ayodhyadharshan.com/ayodhya-prayagraj-varanasi-tour-package.html",
    "blog-ayodhya-to-varanasi-distance-travel-guide.html": "https://www.ayodhyadharshan.com/ayodhya-varanasi-tour-package.html",
    "blog-ayodhya-tour-package-from-delhi-cost.html": "https://www.ayodhyadharshan.com/delhi-to-ayodhya-tour-package.html",
}

def fix_markdown_bold(html):
    # Only replace **text** inside <body> and outside <script>/<style>
    body_match = re.search(r"(<body[^>]*>)(.*)(</body>)", html, re.S | re.I)
    if not body_match:
        return html
    pre, body, post = body_match.group(1), body_match.group(2), body_match.group(3)
    
    # Split by script/style blocks so we don't touch JS
    parts = re.split(r"(<script\b[^>]*>.*?</script>|<style\b[^>]*>.*?</style>)", body, flags=re.S | re.I)
    for i in range(0, len(parts), 2):
        # Clean malformed bold artifacts like "** or **" or "** on train **" first
        parts[i] = parts[i].replace("** or **", " or ").replace("** on train **", " on train ")
        parts[i] = re.sub(r"\*\*([^*\n<]{2,90}?)\*\*", r"<strong>\1</strong>", parts[i])
    
    return html[:body_match.start()] + pre + "".join(parts) + post + html[body_match.end():]

def inject_image_dimensions(html):
    def repl_img(match):
        tag = match.group(0)
        if "width=" in tag and "height=" in tag:
            return tag
        src_m = re.search(r'src=["\']([^"\']+)["\']', tag)
        if not src_m:
            return tag
        src = src_m.group(1)
        if src in IMAGE_DIMS:
            w, h = IMAGE_DIMS[src]
            # Insert width & height right after <img
            if "width=" not in tag and "height=" not in tag:
                tag = tag.replace("<img ", f'<img width="{w}" height="{h}" ', 1)
        return tag

    return re.sub(r"<img\s+[^>]+>", repl_img, html, flags=re.I)

def extract_visual_faqs(html):
    faqs = []
    # Pattern 1: <details...><summary...>Q</summary>...<p...>A</p>...</details>
    for m in re.finditer(r"<details[^>]*>\s*<summary[^>]*>(.*?)</summary>(.*?)</details>", html, re.S | re.I):
        q = re.sub(r"<[^>]+>", " ", m.group(1))
        q = unescape(re.sub(r"\s+", " ", q).strip())
        a = re.sub(r"<[^>]+>", " ", m.group(2))
        a = unescape(re.sub(r"\s+", " ", a).strip())
        if q and a:
            faqs.append((q, a))
    if faqs:
        return faqs

    # Pattern 2: <h2 id="faq">...</h2> followed by <h3>Q</h3><p>A</p>
    faq_sec = re.search(r'<h2[^>]*id=["\']faq["\'][^>]*>.*?</h2>(.*?)(?:</div>\s*<div|<footer|</article>)', html, re.S | re.I)
    if faq_sec:
        block = faq_sec.group(1)
        for m in re.finditer(r"<h3[^>]*>(.*?)</h3>\s*<p[^>]*>(.*?)</p>", block, re.S | re.I):
            q = unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(1))).strip())
            a = unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(2))).strip())
            if q and a:
                faqs.append((q, a))
    return faqs

def inject_missing_schemas(fname, html):
    head_end = html.find("</head>")
    if head_end == -1:
        return html
    
    additions = []
    
    # Check existing schema types
    types = set()
    for s in re.findall(r'<script\s+type=["\']application/ld\+json["\']>(.*?)</script>', html, re.S):
        try:
            obj = json.loads(s.strip())
            if isinstance(obj, dict):
                if "@type" in obj: types.add(str(obj["@type"]))
                for g in obj.get("@graph", []):
                    if isinstance(g, dict) and "@type" in g: types.add(str(g["@type"]))
        except:
            pass

    # 1. Inject FAQPage if missing & visual FAQs exist
    if "FAQPage" not in types and fname not in ("google0dc20d35f8fb3bcd.html", "feedback.html", "thankyou.html", "privacy-policy.html", "terms.html"):
        faqs = extract_visual_faqs(html)
        if faqs:
            faq_schema = {
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": q,
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": a
                        }
                    } for q, a in faqs
                ]
            }
            additions.append(f'<script type="application/ld+json">\n{json.dumps(faq_schema, indent=2, ensure_ascii=False)}\n</script>')

    # 2. Inject BreadcrumbList if missing (all non-index content pages)
    skip_bc = {"index.html", "google0dc20d35f8fb3bcd.html", "feedback.html", "thankyou.html", "ayodhya-dharshan-tour-package.html"}
    if "BreadcrumbList" not in types and fname not in skip_bc:
        tm = re.search(r"<title>(.*?)</title>", html, re.S | re.I)
        page_title = unescape(re.sub(r"\s+", " ", tm.group(1)).strip()) if tm else fname.replace(".html", "").replace("-", " ").title()
        short_name = page_title.split(":")[0].strip() if ":" in page_title else page_title[:55]
        
        if fname.startswith("blog-"):
            items = [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.ayodhyadharshan.com/"},
                {"@type": "ListItem", "position": 2, "name": "Blog", "item": "https://www.ayodhyadharshan.com/blog.html"},
                {"@type": "ListItem", "position": 3, "name": short_name, "item": f"https://www.ayodhyadharshan.com/{fname}"}
            ]
        elif "guide" in fname:
            items = [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.ayodhyadharshan.com/"},
                {"@type": "ListItem", "position": 2, "name": "Destinations", "item": "https://www.ayodhyadharshan.com/destinations.html"},
                {"@type": "ListItem", "position": 3, "name": short_name, "item": f"https://www.ayodhyadharshan.com/{fname}"}
            ]
        else:
            items = [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.ayodhyadharshan.com/"},
                {"@type": "ListItem", "position": 2, "name": short_name, "item": f"https://www.ayodhyadharshan.com/{fname}"}
            ]
        
        bc_schema = {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": items
        }
        additions.append(f'<script type="application/ld+json">\n{json.dumps(bc_schema, indent=2, ensure_ascii=False)}\n</script>')

    if additions:
        block = "\n".join(additions) + "\n"
        html = html[:head_end] + block + html[head_end:]
    return html

def main():
    stats = {"dead_links": 0, "md": 0, "img": 0, "schema": 0}
    for fpath in sorted(glob.glob(os.path.join(ROOT_DIR, "*.html"))):
        fname = os.path.basename(fpath)
        if fname == "google0dc20d35f8fb3bcd.html":
            continue
        with open(fpath, "r", encoding="utf-8") as f:
            orig = f.read()
        html = orig

        # 1. Dead link replacement
        if fname in DEAD_LINK_MAP and "https://book.ayodhyadharshan.com/" in html:
            html = html.replace("https://book.ayodhyadharshan.com/", DEAD_LINK_MAP[fname])
            stats["dead_links"] += 1

        # 2. Markdown **bold** fix
        new_html = fix_markdown_bold(html)
        if new_html != html:
            stats["md"] += 1
            html = new_html

        # 3. Missing image dimensions fix
        new_html = inject_image_dimensions(html)
        if new_html != html:
            stats["img"] += 1
            html = new_html

        # 4. Missing FAQPage + BreadcrumbList schemas
        new_html = inject_missing_schemas(fname, html)
        if new_html != html:
            stats["schema"] += 1
            html = new_html

        if html != orig:
            with open(fpath, "w", encoding="utf-8") as f:
                f.write(html)

    print(f"Pass 1 complete: {stats}")

if __name__ == "__main__":
    main()
