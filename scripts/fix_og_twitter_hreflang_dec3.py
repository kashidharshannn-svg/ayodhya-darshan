import os
import re
import glob
import html as htmllib

ROOT_DIR = "/Users/rishabhjaiswal/ayodhya-darshan"

HREFLANG_PAGES = {
    "about.html": "https://www.ayodhyadharshan.com/about.html",
    "blog.html": "https://www.ayodhyadharshan.com/blog.html",
    "contact.html": "https://www.ayodhyadharshan.com/contact.html",
    "destinations.html": "https://www.ayodhyadharshan.com/destinations.html",
    "services.html": "https://www.ayodhyadharshan.com/services.html",
    "ayodhya-dharshan-tour-package.html": "https://www.ayodhyadharshan.com/ayodhya-tour-package.html",
}

def main():
    og_fixed = 0
    tw_fixed = 0
    hreflang_fixed = 0

    for fpath in sorted(glob.glob(os.path.join(ROOT_DIR, "*.html"))):
        fname = os.path.basename(fpath)
        if fname == "google0dc20d35f8fb3bcd.html":
            continue
        with open(fpath, "r", encoding="utf-8") as f:
            html = f.read()
        orig = html

        # 1. Extract clean <title>
        tm = re.search(r"<title>(.*?)</title>", html, re.S | re.I)
        if tm:
            clean_title = re.sub(r"\s+", " ", tm.group(1)).strip()
            # Ensure proper escaping for attribute
            title_attr = clean_title.replace('"', "&quot;")

            # Fix truncated og:title (ending in "..." or broken HTML entity)
            og_m = re.search(r'(<meta\s+property="og:title"\s+content=")([^"]*)(")', html, re.I)
            if og_m:
                val = og_m.group(2)
                if val.endswith("...") or val.endswith("&am") or val.endswith("&"):
                    html = html[:og_m.start()] + f'{og_m.group(1)}{title_attr}{og_m.group(3)}' + html[og_m.end():]
                    og_fixed += 1

            # Fix broken/truncated twitter:title
            tw_m = re.search(r'(<meta\s+name="twitter:title"\s+content=")([^"]*)(")', html, re.I)
            if tw_m:
                val = tw_m.group(2)
                if "..." in val or val.endswith(("&am", "&", " ")) or (fname == "blog-ayodhya-food-guide-sattvic-cuisine.html"):
                    html = html[:tw_m.start()] + f'{tw_m.group(1)}{title_attr}{tw_m.group(3)}' + html[tw_m.end():]
                    tw_fixed += 1

        # 2. Fix wrong hreflang pointing to homepage on non-home pages
        if fname in HREFLANG_PAGES:
            target_url = HREFLANG_PAGES[fname]
            new_html = re.sub(
                r'(<link\s+rel="alternate"\s+hreflang="(?:en-IN|hi-IN|x-default)"\s+href=")[^"]*(")',
                rf'\1{target_url}\2',
                html
            )
            if new_html != html:
                html = new_html
                hreflang_fixed += 1

        if html != orig:
            with open(fpath, "w", encoding="utf-8") as f:
                f.write(html)

    print(f"✅ Fixed og:title in {og_fixed} files, twitter:title in {tw_fixed} files, hreflang in {hreflang_fixed} files.")

if __name__ == "__main__":
    main()
