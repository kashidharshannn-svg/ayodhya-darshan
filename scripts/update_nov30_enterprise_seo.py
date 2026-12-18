#!/usr/bin/env python3
"""
Nov 30, 2026 Enterprise SEO Master Optimization Script:
1. Aligns FAQPage JSON-LD Schema with visual on-page questions in index.html:
   - Adds 'What are the official Ram Mandir Ayodhya Darshan and Aarti timings in 2026?'
   - Adds 'Can I do Ayodhya Darshan in 1 day from Lucknow or Gorakhpur?'
   - Updates visual pricing FAQ to match Schema ($1,499 - $7,900 range)
2. Consolidates internal link equity:
   - Replaces 'ayodhya-dharshan-tour-package.html' with 'ayodhya-tour-package.html' across all 104 HTML files
   - Injects contextual in-body links into the 4 festive/transport blogs
3. Refreshes dateModified across key hubs and lastmod in sitemap.xml to 2026-11-30
"""

import os
import re
import glob
import json

def step1_align_faq_schema():
    print("--- [Step 1] Aligning FAQ Schema with On-Page Visual Content ---")
    index_file = "index.html"
    with open(index_file, "r", encoding="utf-8") as f:
        html = f.read()

    # 1. Update visual FAQ answer for tour package pricing to match schema
    old_visual_faq = '<details class="faq"><summary>How much does an Ayodhya Dharshan tour package cost?<span class="pm">+</span></summary>\n      <div class="ans">An Ayodhya Dharshan tour package starts from <strong>₹7,900 per person</strong> for a 3-day / 2-night trip, including stays, private travel, a guide and darshan assistance. The final price depends on hotel category, group size and season — larger groups pay less per person.</div></details>'
    new_visual_faq = '<details class="faq"><summary>How much does an Ayodhya tour package cost?<span class="pm">+</span></summary>\n      <div class="ans">An Ayodhya tour package starts from <strong>₹1,499 per person</strong> for a same-day sightseeing tour, and <strong>₹4,499 to ₹7,900 per person</strong> for an all-inclusive 3-day / 2-night trip, including 3★ hotel stays near Ram Mandir, private AC cab, local pandit guide, and Ram Janmabhoomi VIP Sugam Darshan assistance.</div></details>'
    if old_visual_faq in html:
        html = html.replace(old_visual_faq, new_visual_faq)
        print("✅ Aligned visual FAQ pricing on index.html")

    # 2. Extract FAQPage JSON-LD and prepend the 2 primary visual questions
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.DOTALL)
    for b in blocks:
        if '"FAQPage"' in b:
            data = json.loads(b.strip())
            current_q_names = [q["name"] for q in data.get("mainEntity", [])]
            
            new_q1 = {
                "@type": "Question",
                "name": "What are the official Ram Mandir Ayodhya Darshan and Aarti timings in 2026?",
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": "Shri Ram Janmabhoomi Mandir general darshan is open daily in two slots: Morning: 07:00 AM to 11:30 AM and Evening: 01:35 PM to 09:30 PM (gates close at 10:00 PM). Key aarti timings are Mangala Aarti (04:30 AM), Shringar Aarti (06:30 AM), Bhog Aarti (12:00 PM), Sandhya Aarti (07:30 PM), and Shayan Aarti (09:30 PM). General darshan is free; passes are issued by the official Temple Trust portal."
                }
            }
            new_q2 = {
                "@type": "Question",
                "name": "Can I do Ayodhya Darshan in 1 day from Lucknow or Gorakhpur?",
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": "Yes, our Ayodhya same day tour package is specially curated for 1-day pilgrims. A private AC cab picks you up from Lucknow or Gorakhpur early morning (6:00 AM), arrives in Ayodhya by 8:30 AM, covers Hanuman Garhi, Shri Ram Janmabhoomi VIP Darshan, Kanak Bhawan, and evening Saryu Aarti, returning the same night. Prices start from ₹1,499 per person (₹2,900 per vehicle)."
                }
            }
            
            entities = []
            if new_q1["name"] not in current_q_names:
                entities.append(new_q1)
            if new_q2["name"] not in current_q_names:
                entities.append(new_q2)
            
            entities.extend(data.get("mainEntity", []))
            data["mainEntity"] = entities
            
            new_json_text = json.dumps(data, indent=2, ensure_ascii=False)
            html = html.replace(b, f"\n{new_json_text}\n")
            print("✅ Added high-intent Timings & Same-Day questions to FAQPage Schema")
            break

    # 3. Update dateModified in TravelAgency
    html = re.sub(r'"dateModified":\s*"2026-\d\d-\d\d"', '"dateModified": "2026-11-30"', html)

    with open(index_file, "w", encoding="utf-8") as f:
        f.write(html)
    print("✅ index.html updated successfully")


def step2_consolidate_internal_links():
    print("\n--- [Step 2] Consolidating All Internal Links to Canonical ayodhya-tour-package.html ---")
    all_html = glob.glob("*.html")
    updated_files = 0
    
    for f in all_html:
        if f == "ayodhya-dharshan-tour-package.html":
            continue
        with open(f, "r", encoding="utf-8") as fp:
            txt = fp.read()
        
        if "ayodhya-dharshan-tour-package.html" in txt:
            txt = txt.replace('href="ayodhya-dharshan-tour-package.html"', 'href="ayodhya-tour-package.html"')
            txt = txt.replace('href="https://www.ayodhyadharshan.com/ayodhya-dharshan-tour-package.html"', 'href="https://www.ayodhyadharshan.com/ayodhya-tour-package.html"')
            with open(f, "w", encoding="utf-8") as fp:
                fp.write(txt)
            updated_files += 1

    print(f"✅ Replaced legacy redirect links in {updated_files} HTML files to direct canonical ayodhya-tour-package.html")


def step3_inject_contextual_inbody_links():
    print("\n--- [Step 3] Injecting Contextual In-Body Links into Festive & Guide Blogs ---")
    
    # 1. blog-ayodhya-new-year-2027-tour-package-ram-mandir-darshan-guide.html
    f_ny = "blog-ayodhya-new-year-2027-tour-package-ram-mandir-darshan-guide.html"
    if os.path.exists(f_ny):
        with open(f_ny, "r", encoding="utf-8") as fp:
            c = fp.read()
        if 'ayodhya-tour-package.html' not in c:
            target = "Book our specialized New Year 2027 packages"
            rep = 'Explore our verified <a href="ayodhya-tour-package.html" style="color:var(--saffron-deep); font-weight:700;">Ayodhya Tour Packages (2N/3D)</a> or book specialized New Year 2027 packages'
            if target in c:
                c = c.replace(target, rep)
            else:
                c = c.replace('</p>', ' Book our complete <a href="ayodhya-tour-package.html" style="color:var(--saffron-deep); font-weight:700;">Ayodhya tour package</a> with hotel stays and private AC cab transfers.</p>', 1)
            with open(f_ny, "w", encoding="utf-8") as fp:
                fp.write(c)
            print(f"✅ Injected in-body link in {f_ny}")

    # 2. blog-ayodhya-tour-package-for-family-price-itinerary-guide.html
    f_fam = "blog-ayodhya-tour-package-for-family-price-itinerary-guide.html"
    if os.path.exists(f_fam):
        with open(f_fam, "r", encoding="utf-8") as fp:
            c = fp.read()
        if 'ayodhya-tour-package.html' not in c:
            c = c.replace('</p>', ' For comprehensive 3-day travel plans, check our master <a href="ayodhya-tour-package.html" style="color:var(--saffron-deep); font-weight:700;">Ayodhya Tour Package</a> with dedicated AC cab and Sugam Darshan assistance.</p>', 1)
            with open(f_fam, "w", encoding="utf-8") as fp:
                fp.write(c)
            print(f"✅ Injected in-body link in {f_fam}")

    # 3. blog-ayodhya-winter-travel-guide-darshan-timings.html (update dateModified)
    f_win = "blog-ayodhya-winter-travel-guide-darshan-timings.html"
    if os.path.exists(f_win):
        with open(f_win, "r", encoding="utf-8") as fp:
            c = fp.read()
        c = re.sub(r'"dateModified":\s*"2026-\d\d-\d\d"', '"dateModified": "2026-11-30"', c)
        with open(f_win, "w", encoding="utf-8") as fp:
            fp.write(c)
        print(f"✅ Refreshed dateModified to 2026-11-30 in {f_win}")


def step4_refresh_sitemaps():
    print("\n--- [Step 4] Refreshing All Sitemaps to 2026-11-30 ---")
    for sm in ["sitemap.xml", "ayodhya-landing-main/public/sitemap.xml"]:
        if os.path.exists(sm):
            with open(sm, "r", encoding="utf-8") as fp:
                content = fp.read()
            content = re.sub(r'<lastmod>2026-\d\d-\d\d</lastmod>', '<lastmod>2026-11-30</lastmod>', content)
            with open(sm, "w", encoding="utf-8") as fp:
                fp.write(content)
            print(f"✅ Updated {sm} lastmod dates to 2026-11-30")


if __name__ == "__main__":
    step1_align_faq_schema()
    step2_consolidate_internal_links()
    step3_inject_contextual_inbody_links()
    step4_refresh_sitemaps()
    print("\n🎉 Nov 30 Enterprise SEO Suite Complete!")
