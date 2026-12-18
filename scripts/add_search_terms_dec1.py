import os
import re
import glob

ROOT_DIR = "/Users/rishabhjaiswal/ayodhya-darshan"

# Step 1: Fix corrupted LaTeX arrow artifacts ($ \t o $) across HTML files
def fix_arrow_artifacts(html):
    return html.replace("$\to$", "➔").replace("$\t o$", "➔").replace("$\to$", "➔").replace("$\to$", "➔").replace("$\x09o$", "➔")

# Step 2: Meta keywords + natural contextual copy upgrades derived directly from Google Ads Search Terms Report
PAGE_UPGRADES = {
    "index.html": {
        "add_keywords": [
            "ayodhya ram mandir tour package",
            "ayodhya ram mandir tour package price",
            "ayodhya local tour packages",
            "only ayodhya tour package",
            "ayodhya family tour packages",
            "ayodhya group tour packages",
            "varanasi prayagraj ayodhya tour package price",
            "kashi gaya prayagraj ayodhya tour package",
            "pune to ayodhya tour package",
            "nagpur to ayodhya tour package",
            "सुगम दर्शन अयोध्या",
            "अयोध्या राम मंदिर दर्शन",
            "अयोध्या टूर पैकेज"
        ]
    },
    "ayodhya-tour-package.html": {
        "add_keywords": [
            "ayodhya ram mandir tour package",
            "ayodhya ram mandir tour package price",
            "only ayodhya tour package",
            "ayodhya local tour packages",
            "ayodhya package tour",
            "ayodhya chhapaiya tour package",
            "ayodhya family tour packages",
            "ayodhya tour for senior citizens",
            "ayodhya tour packages for couple",
            "ayodhya group tour packages",
            "अयोध्या टूर पैकेज",
            "सुगम दर्शन अयोध्या"
        ],
        "after_needle": "<strong>Ram Mandir Entry Rules &amp; Documents:</strong> All pilgrims must carry a valid original Government ID (Aadhaar Card, Passport, or Voter ID). Mobile phones, smartwatches, belts, wallets, and leather items are restricted inside temple premises. Free locker facility is available at the entry complex. Our tour guide assists you smoothly through the security queue.\n        </p>",
        "inject_html": """
        <p style="font-size:0.94rem; color:var(--ink-2); line-height:1.65; margin-top:12px; background:#fff7ed; padding:12px 16px; border-radius:8px; border-left:3px solid var(--saffron-deep);">
          <strong>Flexible Custom Plans &amp; Chhapaiya Extension:</strong> Whether you want an <strong>only Ayodhya tour package</strong>, <strong>Ayodhya local tour packages</strong>, <strong>Ayodhya tour packages for family &amp; couples</strong>, or an <strong>Ayodhya Chhapaiya tour package</strong> covering Shri Swaminarayan Janmasthan (48 km from Ayodhya), our transparent <strong>Ayodhya Ram Mandir tour package price</strong> covers private AC cabs and senior-friendly <em>Sugam Darshan अयोध्या</em> assistance.
        </p>"""
    },
    "ayodhya-same-day-tour.html": {
        "add_keywords": [
            "ayodhya one day tour package",
            "ayodhya local tour packages",
            "ayodhya sightseeing package",
            "ayodhya 1 day trip",
            "varanasi to ayodhya one day tour package",
            "lucknow to ayodhya one day tour package",
            "ayodhya tour by car"
        ]
    },
    "ayodhya-varanasi-tour-package.html": {
        "add_keywords": [
            "ayodhya kashi tour package",
            "ayodhya and kashi tour package",
            "varanasi ayodhya tour package",
            "kashi ayodhya tour package",
            "varanasi and ayodhya tour package",
            "tour package for ayodhya and varanasi",
            "varanasi ayodhya tour package price",
            "ayodhya kashi trip package",
            "kashi vishwanath ayodhya tour package",
            "varanasi to ayodhya one day tour package"
        ]
    },
    "ayodhya-prayagraj-varanasi-tour-package.html": {
        "add_keywords": [
            "varanasi prayagraj ayodhya tour package",
            "varanasi prayagraj ayodhya tour package price",
            "varanasi ayodhya prayagraj tour package",
            "ayodhya varanasi and prayagraj tour package",
            "tour package for ayodhya varanasi and prayagraj",
            "ayodhya kashi prayagraj tour package",
            "prayagraj ayodhya varanasi tour package",
            "lucknow ayodhya prayagraj varanasi tour package",
            "kashi prayagraj ayodhya tour package"
        ]
    },
    "ayodhya-prayagraj-chitrakoot-varanasi-tour-package.html": {
        "add_keywords": [
            "varanasi prayagraj ayodhya chitrakoot tour package",
            "varanasi prayagraj ayodhya chitrakoot tour package price",
            "ayodhya kashi prayagraj chitrakoot tour package",
            "ayodhya varanasi prayagraj chitrakoot tour package",
            "ayodhya chitrakoot tour package"
        ]
    },
    "ahmedabad-to-ayodhya-tour-package.html": {
        "add_keywords": [
            "ayodhya tour packages from ahmedabad",
            "ayodhya package from ahmedabad",
            "ahmedabad to ayodhya package",
            "ayodhya tour packages from vadodara",
            "ayodhya tour packages from surat",
            "rajkot to ayodhya tour package",
            "ayodhya varanasi prayagraj tour package from ahmedabad",
            "ayodhya chhapaiya tour package"
        ],
        "after_needle": "Designed specifically for pilgrims arriving from Ahmedabad (Sardar Vallabhbhai Patel International Airport / Sabarmati &amp; Kalupur Junction).</p>",
        "inject_html": """
        <div style="background:#fff7ed; border-left:4px solid var(--saffron-deep); padding:14px 18px; border-radius:0 8px 8px 0; margin:16px 0 24px; font-size:0.94rem; color:#444; line-height:1.65;">
          <strong>Gujarat Pilgrim Hubs &amp; Chhapaiya Darshan:</strong> Devotees booking <strong>Ayodhya tour packages from Ahmedabad, Vadodara, Surat, and Rajkot</strong> can add our popular <strong>Ayodhya Chhapaiya tour package</strong> (Swaminarayan Janmasthan, 48 km away) or extend into an <strong>Ayodhya Varanasi Prayagraj tour package from Ahmedabad</strong> with pure sattvic Jain/Kathiyawadi veg meals.
        </div>"""
    },
    "bengaluru-to-ayodhya-tour-package.html": {
        "add_keywords": [
            "bangalore to ayodhya tour package",
            "bangalore to ayodhya trip package",
            "ayodhya package from bangalore",
            "ayodhya tour packages from bangalore price",
            "ayodhya ram mandir package from bangalore",
            "kashi ayodhya tour package from bangalore",
            "kashi ayodhya prayagraj tour package from bangalore",
            "ayodhya tour package from coimbatore",
            "ayodhya tour package from kerala",
            "ayodhya tour package from mangalore",
            "ayodhya package from mysore"
        ],
        "after_needle": "Designed specifically for pilgrims arriving from Bengaluru (Kempegowda International Airport / KSR Bengaluru City Junction).</p>",
        "inject_html": """
        <div style="background:#fff7ed; border-left:4px solid var(--saffron-deep); padding:14px 18px; border-radius:0 8px 8px 0; margin:16px 0 24px; font-size:0.94rem; color:#444; line-height:1.65;">
          <strong>South India Regional Departures &amp; Combo Tours:</strong> Along with our top-booked <strong>Bangalore to Ayodhya trip package</strong> and <strong>Kashi Ayodhya Prayagraj tour package from Bangalore</strong>, we arrange flight/train packages from <strong>Mysore, Mangalore, Coimbatore, and Kerala (Kochi/Trivandrum)</strong> with Kannada/English/Malayalam-friendly guides and South Indian vegetarian breakfast.
        </div>"""
    },
    "mumbai-to-ayodhya-tour-package.html": {
        "add_keywords": [
            "ayodhya tour packages from mumbai",
            "mumbai to ayodhya package",
            "ayodhya package from mumbai",
            "best ayodhya tour packages from mumbai",
            "up tour packages from mumbai",
            "ayodhya tour packages from nashik",
            "ayodhya prayagraj varanasi tour package from mumbai"
        ]
    },
    "chennai-to-ayodhya-tour-package.html": {
        "add_keywords": [
            "chennai ayodhya tour package",
            "ayodhya ramar temple tour packages from chennai",
            "ayodhya tour package from chennai",
            "kashi ayodhya tour package from chennai",
            "ayodhya tour package from trivandrum",
            "ayodhya tour package from coimbatore"
        ]
    },
    "hyderabad-to-ayodhya-tour-package.html": {
        "add_keywords": [
            "ayodhya tour package from hyderabad",
            "ayodhya tour packages from hyderabad",
            "hyderabad to ayodhya package",
            "kashi ayodhya tour package from hyderabad",
            "kashi prayagraj ayodhya tour package from hyderabad"
        ]
    },
    "delhi-to-ayodhya-tour-package.html": {
        "add_keywords": [
            "delhi to ayodhya tour package",
            "delhi to ayodhya tour package price",
            "ayodhya tour package from delhi",
            "ayodhya packages from delhi",
            "varanasi ayodhya tour package from delhi",
            "delhi to ayodhya varanasi prayagraj tour package",
            "chandigarh to ayodhya tour package",
            "jaipur to ayodhya tour package",
            "delhi agra mathura vrindavan ayodhya tour package"
        ]
    },
    "kolkata-to-ayodhya-tour-package.html": {
        "add_keywords": [
            "ayodhya tour package from kolkata",
            "ayodhya tour packages from kolkata",
            "varanasi ayodhya tour package from kolkata",
            "ayodhya tour package from bhubaneswar"
        ]
    },
    "lucknow-to-ayodhya-same-day-tour-package.html": {
        "add_keywords": [
            "lucknow to ayodhya one day tour package",
            "lucknow to ayodhya one day tour package price",
            "lucknow ayodhya tour package",
            "lucknow ayodhya varanasi tour package price",
            "lucknow ayodhya prayagraj varanasi tour package"
        ]
    },
    "blog-ayodhya-kashi-mathura-7-day-tour-package-itinerary.html": {
        "add_keywords": [
            "ayodhya mathura vrindavan tour package",
            "ayodhya varanasi mathura vrindavan tour package",
            "mathura vrindavan ayodhya varanasi tour package price",
            "kashi ayodhya vrindavan tour package",
            "delhi agra mathura vrindavan ayodhya tour package"
        ]
    },
    "services.html": {
        "add_keywords": [
            "ayodhya ram mandir tour package price",
            "ayodhya local tour packages",
            "ayodhya group tour packages",
            "ayodhya family tour packages",
            "ayodhya tour packages for couple",
            "up tour packages",
            "varanasi prayagraj ayodhya tour package price"
        ]
    }
}

def main():
    # 1. Fix corrupted arrows globally
    arrow_fixes = 0
    for fpath in sorted(glob.glob(os.path.join(ROOT_DIR, "*.html"))):
        with open(fpath, "r", encoding="utf-8") as f:
            orig = f.read()
        fixed = orig.replace("$\to$", "➔").replace("$\t o$", "➔").replace("$\t o$", "➔")
        # Catch exact literal dollar + tab + o + dollar
        fixed = fixed.replace("$\to$", "➔").replace("$\t" + "o$", "➔").replace("$\x09o$", "➔")
        if fixed != orig:
            with open(fpath, "w", encoding="utf-8") as f:
                f.write(fixed)
            arrow_fixes += 1
    print(f"✅ Fixed LaTeX arrow artifacts in {arrow_fixes} files.")

    # 2. Enrich meta keywords + contextual text on target pages
    meta_pattern = re.compile(r'<meta\s+name="keywords"\s+content="([^"]*)"', re.IGNORECASE)
    enriched = 0
    for fname, cfg in PAGE_UPGRADES.items():
        fpath = os.path.join(ROOT_DIR, fname)
        if not os.path.exists(fpath):
            print(f"⚠️ Missing file: {fname}")
            continue
        with open(fpath, "r", encoding="utf-8") as f:
            html = f.read()
        orig = html

        m = meta_pattern.search(html)
        if m:
            existing = m.group(1)
            to_add = [kw for kw in cfg["add_keywords"] if kw.lower() not in existing.lower()]
            if to_add:
                new_kws = existing + ", " + ", ".join(to_add)
                html = html[:m.start()] + f'<meta name="keywords" content="{new_kws}"' + html[m.end():]

        if "after_needle" in cfg and "inject_html" in cfg:
            if cfg["after_needle"] in html and cfg["inject_html"].strip()[:40] not in html:
                html = html.replace(cfg["after_needle"], cfg["after_needle"] + cfg["inject_html"], 1)

        if html != orig:
            with open(fpath, "w", encoding="utf-8") as f:
                f.write(html)
            enriched += 1
            print(f"✅ Enriched search terms on: {fname}")

    print(f"🎉 Enriched {enriched} landing pages cleanly!")

if __name__ == "__main__":
    main()
