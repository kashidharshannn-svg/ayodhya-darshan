import os
import re
import json
import html as htmllib

ROOT_DIR = "/Users/rishabhjaiswal/ayodhya-darshan"

GUIDE_UPGRADES = {
    "varanasi-guide.html": {
        "hero_img": "assets/destinations/ganga-aarti.webp",
        "package_url": "varanasi-same-day-tour-package.html",
        "package_label": "Book Varanasi Tour Package",
        "quick_answer": "Varanasi (Kashi) is located 200 km southeast of Ayodhya (approx. 4 hours by AC cab or 3 hours by Vande Bharat Express). Top sacred landmarks include Shri Kashi Vishwanath Jyotirlinga Corridor (Gate No. 4 Sugam Entry), Dashashwamedh Ghat Ganga Aarti at 6:30 PM, Kaal Bhairav Mandir, and Sarnath.",
        "table_title": "Verified Varanasi (Kashi) Darshan Timings &amp; Distance Guide (2026–2027)",
        "rows": [
            ("Shri Kashi Vishwanath Mandir", "03:00 AM – 11:00 PM (Mangala Aarti 3 AM)", "Free General Entry | ₹250 Sugam Pass"),
            ("Dashashwamedh Ganga Aarti", "06:30 PM – 07:30 PM (Winter) / 07:00 PM (Summer)", "Free Ghat View | Boat Viewing ₹200–₹400"),
            ("Kaal Bhairav &amp; Annapurna Temple", "05:00 AM – 01:30 PM &amp; 04:00 PM – 10:00 PM", "Free Entry (No Mobile/Leather Inside)"),
            ("Sarnath &amp; Dhamek Stupa", "Sunrise – Sunset (10 km from Kashi Ghats)", "Indian ₹25 / Museum ₹5"),
        ],
        "faqs": [
            ("What are the Kashi Vishwanath Mandir darshan timings in 2026?", "Kashi Vishwanath Temple opens daily at 3:00 AM for Mangala Aarti and closes around 11:00 PM after Shayan Aarti. General darshan runs seamlessly between Bhog breaks, with Gate No. 4 offering priority Sugam Darshan passes."),
            ("How many days are required for Varanasi &amp; Ayodhya together?", "A 4-Day / 3-Night itinerary comfortably covers Ayodhya Ram Mandir (1.5 days) and Varanasi Kashi Vishwanath, morning boat ride, Ganga Aarti, and Sarnath (2 days), with a 4-hour highway cab transfer."),
            ("What time does Dashashwamedh Ghat Ganga Aarti start?", "The evening Ganga Aarti at Dashashwamedh Ghat starts around 6:30 PM during winter months (Nov–Feb) and 7:00 PM in summer. Reach 45 minutes early for front-row ghat steps or reserved boat seating.")
        ]
    },
    "prayagraj-guide.html": {
        "hero_img": "assets/destinations/triveni-sangam.webp",
        "package_url": "prayagraj-tour-package.html",
        "package_label": "Book Prayagraj Sangam Package",
        "quick_answer": "Prayagraj (Tirtharaj) sits 165 km south of Ayodhya (3.5 hours via NH330 highway). Pilgrims take a reserved wooden boat to the exact Triveni Sangam confluence of Ganga, Yamuna, and Saraswati rivers, followed by Bade Hanuman Ji Mandir, Akshayavat Tree, and Alopi Devi Shaktipeeth.",
        "table_title": "Prayagraj Sangam Boat Rates, Temple Timings &amp; Distance (2026–2027)",
        "rows": [
            ("Triveni Sangam Boat Snan", "05:30 AM – 06:30 PM Daily", "Reserved Boat ₹1,000–₹1,500 | Shared ₹150–₹200"),
            ("Bade Hanuman Ji Mandir (Lete Hanuman)", "06:00 AM – 12:00 PM &amp; 04:00 PM – 09:00 PM", "Free Entry (Closes Noon for Shringar)"),
            ("Akshayavat &amp; Patalpuri Temple", "06:30 AM – 05:30 PM Daily", "Free Regulated Entry inside Fort Zone"),
            ("Alopi Devi Shaktipeeth &amp; Anand Bhawan", "06:00 AM – 09:00 PM (Museum 9:30 AM–5 PM Mon closed)", "Free Temple Entry | Minimal Museum Fee"),
        ],
        "faqs": [
            ("How far is Prayagraj Triveni Sangam from Ayodhya?", "Prayagraj is approximately 165 km from Ayodhya Ram Mandir, taking 3 to 3.5 hours via clean 4-lane NH330 highway through Sultanpur and Pratapgarh."),
            ("How long does a Triveni Sangam holy bath boat trip take?", "A complete Triveni Sangam boat trip from Boat Club Ghat or Qila Ghat takes 1.5 to 2 hours including rowing to the mid-river confluence, sankalp rituals, and return."),
            ("Can Prayagraj be covered on a 1-day trip between Ayodhya and Varanasi?", "Yes! Our Ayodhya–Prayagraj–Varanasi 5-Day circuit breaks cleanly at Prayagraj on Day 3 for morning Sangam Snan and Bade Hanuman darshan before continuing to Kashi.")
        ]
    },
    "chitrakoot-guide.html": {
        "hero_img": "assets/destinations/mandakini-river.webp",
        "title_override": "Chitrakoot Travel Guide: Kamadgiri &amp; Ramghat (2026)",
        "package_url": "chitrakoot-tour-package.html",
        "package_label": "Book Chitrakoot Tour Package",
        "quick_answer": "Chitrakoot Dham lies 275 km southwest of Ayodhya (~5.5 hrs by road) and 130 km from Prayagraj (~3 hrs). Key spiritual landmarks of Lord Ram's 11-year forest exile include Kamadgiri Parikrama (5 km paved path), Ramghat Mandakini Aarti, Gupt Godavari Caves, Hanuman Dhara Ropeway, and Sati Anusuya Ashram.",
        "table_title": "Chitrakoot Dham Key Temples, Timings &amp; Distances (2026–2027)",
        "rows": [
            ("Kamadgiri Parikrama Path", "Open 24 Hours (Best: 05:30 AM – 09:30 AM)", "Free (E-rickshaw available for seniors)"),
            ("Ramghat &amp; Mandakini Aarti", "Evening Aarti 06:30 PM – 07:15 PM", "Free Ghat View | Boating ₹100–₹400"),
            ("Gupt Godavari Underground Caves", "07:00 AM – 06:00 PM Daily (18 km from Ramghat)", "Minimal Trust Token (~₹10–₹20)"),
            ("Hanuman Dhara Ropeway &amp; Steps", "06:00 AM – 07:00 PM (360 steps / Cable Car)", "Ropeway ~₹120–₹150 Return"),
        ],
        "faqs": [
            ("Is Kamadgiri Parikrama in Chitrakoot suitable for senior citizens?", "Yes, the 5 km Kamadgiri Parikrama path is cleanly paved and shaded. Battery e-rickshaws and doli facilities are readily available for elderly devotees."),
            ("What is the distance from Prayagraj and Ayodhya to Chitrakoot?", "Chitrakoot is ~130 km (3 hours) from Prayagraj and ~275 km (5.5 hours) from Ayodhya via private AC cab."),
            ("Which railway station is closest to Chitrakoot Dham?", "Chitrakoot Dham Karwi (CKTD) is just 10 km from Ramghat and Kamadgiri, offering convenient express train connections.")
        ]
    },
    "naimisharanya-guide.html": {
        "hero_img": "assets/destinations/ram-mandir.webp",
        "package_url": "naimisharanya-tour-package.html",
        "package_label": "Book Naimisharanya Tour Package",
        "quick_answer": "Naimisharanya (Neemsar), located 85 km northwest of Lucknow (2 hours) and 215 km from Ayodhya (4 hours), is the ancient Tapobhoomi where 88,000 rishis heard the 18 Puranas from Maharishi Ved Vyas. Primary attractions include Chakra Tirth Kund, Maa Lalita Devi Shaktipeeth, Vyas Gaddi, and Hanuman Garhi.",
        "table_title": "Naimisharanya (Neemsar) Sacred Sights &amp; Timings (2026–2027)",
        "rows": [
            ("Chakra Tirth Sacred Kund", "05:00 AM – 09:00 PM Daily", "Free Holy Snan &amp; Parikrama"),
            ("Maa Lalita Devi Shaktipeeth", "05:30 AM – 01:00 PM &amp; 03:30 PM – 09:30 PM", "Free Darshan Entry"),
            ("Vyas Gaddi &amp; Sut Gaddi", "06:00 AM – 08:00 PM Daily", "Free Entry (1 km from Chakra Tirth)"),
            ("Dadhichi Kund (Misrikh)", "06:00 AM – 07:30 PM (10 km away)", "Free Visit (Combined with Neemsar cab)"),
        ],
        "faqs": [
            ("Can we cover Naimisharanya in a 1-day trip from Lucknow or Ayodhya?", "Yes! Naimisharanya is just 85 km (2 hours) from Lucknow, making it an easy 1-day round trip by private AC cab. From Ayodhya, it takes ~4 hours via Barabanki-Lucknow Ring Road."),
            ("What is the religious significance of Chakra Tirth in Naimisharanya?", "According to Puranic tradition, Lord Brahma released a celestial Manomaya Chakra to designate the purest spot for penance; where the wheel struck the earth, water sprang forth creating Chakra Tirth."),
            ("Which temples are mandatory to visit in Naimisharanya?", "Devotees visit Chakra Tirth, Maa Lalita Devi Shaktipeeth, Vyas Gaddi, Hanuman Garhi, Pandav Qila, and Dadhichi Kund at nearby Misrikh.")
        ]
    },
    "vindhyachal-guide.html": {
        "hero_img": "assets/vindhyachal.webp",
        "package_url": "vindhyachal-tour-package.html",
        "package_label": "Book Vindhyachal Devi Package",
        "quick_answer": "Vindhyachal Shaktipeeth lies along the Ganga in Mirzapur district, 65 km southwest of Varanasi (~1.5 hours) and 90 km from Prayagraj (~2 hours). Devotees perform the sacred Trikon Parikrama visiting Maa Vindhyavasini Temple, Kali Khoh Cave Temple, and hilltop Ashtabhuja Devi Mandir.",
        "table_title": "Vindhyachal Trikon Parikrama &amp; Temple Timings (2026–2027)",
        "rows": [
            ("Maa Vindhyavasini Main Temple", "04:00 AM – 12:00 PM &amp; 01:30 PM – 11:30 PM", "Free Queue Entry (VIP Support in Yatra)"),
            ("Kali Khoh Cave Temple", "05:00 AM – 10:00 PM Daily (2.5 km on Trikon loop)", "Free Darshan"),
            ("Ashtabhuja Devi Hilltop Mandir", "05:00 AM – 10:00 PM (Ropeway 7 AM – 7 PM)", "Free Temple | Ropeway Ticket Available"),
            ("Vindhya Corridor &amp; Ganga Ghat Snan", "05:00 AM – 09:00 PM Daily", "Walking distance (300 m from shrine)"),
        ],
        "faqs": [
            ("What is the Trikon Parikrama in Vindhyachal?", "Trikon Parikrama is a 10–12 km sacred triangle connecting Maa Vindhyavasini (Maha Saraswati/Mahamaya), Kali Khoh (Maha Kali), and Ashtabhuja Devi (Maha Lakshmi) symbolizing the three forms of Shakti."),
            ("How far is Vindhyachal from Varanasi and Prayagraj?", "Vindhyachal is located right between both cities: 65 km (1.5 hours) from Varanasi and 90 km (2 hours) from Prayagraj via NH19/NH35."),
            ("Is ropeway available for senior citizens at Ashtabhuja Temple?", "Yes, an electric aerial ropeway connects the base station to both Kali Khoh and Ashtabhuja hilltop temples, saving steep stair climbs for elders.")
        ]
    },
    "mathura-guide.html": {
        "hero_img": "assets/destinations/vishram-ghat.webp",
        "package_url": "mathura-tour-package.html",
        "package_label": "Book Mathura Tour Package",
        "quick_answer": "Mathura, the sacred birthplace of Bhagwan Shri Krishna, lies 150 km south of Delhi via Yamuna Expressway (~2.5 hrs) and 13 km from Vrindavan. Top pilgrimage attractions include Shri Krishna Janmabhoomi Temple Complex, Dwarkadhish Mandir, Vishram Ghat evening Yamuna Aarti, and Gita Mandir.",
        "table_title": "Mathura Temple Darshan Timings &amp; Braj Highlights (2026–2027)",
        "rows": [
            ("Shri Krishna Janmabhoomi Mandir", "05:00 AM – 12:00 PM &amp; 04:00 PM – 09:30 PM", "Free Entry (Strict No-Phone Locker Rule)"),
            ("Dwarkadhish Temple", "06:30 AM – 10:30 AM &amp; 04:00 PM – 07:30 PM", "Free Entry (Festival Darshan Varies)"),
            ("Vishram Ghat &amp; Yamuna Aarti", "Evening Aarti ~06:30 PM – 07:15 PM", "Free Ghat Aarti &amp; Boat Snan"),
            ("Vrindavan Extension (Banke Bihari)", "13 km north (~25 mins drive from Mathura)", "Combined Mathura–Vrindavan Same-Day Loop"),
        ],
        "faqs": [
            ("Are mobile phones and cameras allowed inside Krishna Janmabhoomi Mathura?", "No, mobile phones, cameras, smartwatches, and electronic items are prohibited inside Shri Krishna Janmabhoomi complex. Free/low-cost cloakrooms are located just outside the gate."),
            ("What are Vishram Ghat Yamuna Aarti timings in Mathura?", "The evening Yamuna Aarti at Vishram Ghat takes place around 6:30 PM in winter and 7:00 PM in summer alongside floating diya offerings."),
            ("Can Mathura and Vrindavan be covered in 1 day from Delhi?", "Yes! Starting early from Delhi via Yamuna Expressway (2.5 hrs), families comfortably visit Krishna Janmabhoomi, Dwarkadhish, Vishram Ghat in Mathura plus Banke Bihari and Prem Mandir evening show in Vrindavan.")
        ]
    },
    "vrindavan-guide.html": {
        "hero_img": "assets/destinations/prem-mandir.webp",
        "package_url": "vrindavan-tour-package.html",
        "package_label": "Book Vrindavan Tour Package",
        "quick_answer": "Vrindavan Dham, located 13 km north of Mathura along the Yamuna, is the sacred land of Radha-Krishna's divine leelas. Must-visit sites include Shri Banke Bihari Temple, Prem Mandir's evening musical fountain light show, ISKCON Krishna Balaram Mandir, Nidhivan, and Radha Raman Temple.",
        "table_title": "Vrindavan Temple Darshan &amp; Prem Mandir Show Timings (2026–2027)",
        "rows": [
            ("Shri Banke Bihari Temple (Summer/Winter)", "07:45/08:45 AM – 12:00/1:00 PM &amp; 04:30/05:30 PM – 08:30/09:30 PM", "Free Entry (Best: Early Morning Gate 2/3)"),
            ("Prem Mandir (Temple &amp; Light Show)", "05:30 AM – 12:00 PM &amp; 04:30 PM – 08:30 PM (Show 7:00 PM)", "Free Entry (Musical Fountain Illumination)"),
            ("ISKCON Vrindavan (Krishna Balaram)", "04:10 AM – 01:00 PM &amp; 04:00 PM – 08:30 PM", "Free Darshan &amp; Govinda Dining"),
            ("Nidhivan Raj", "05:00 AM – 12:00 PM &amp; 03:30 PM – 07:00 PM (Winter)", "Free Entry (Closed Strict Before Sunset Night)"),
        ],
        "faqs": [
            ("What time does the Prem Mandir light show start in Vrindavan?", "Prem Mandir's architectural illumination and musical fountain show begins around 7:00 PM in winter (Oct–Mar) and 7:30 PM in summer, remaining open free for visitors till 8:30 PM."),
            ("What are Nidhivan closing rules in Vrindavan?", "No human, visitor, or animal is allowed inside Nidhivan after evening aarti (around 7:00 PM in winter / 8:00 PM in summer); temple gates lock strictly overnight."),
            ("How do private cabs handle Vrindavan narrow temple lanes?", "Private AC cabs park cleanly at designated outer multi-level parking zones (such as Vidyapeeth Chauraha / Prem Mandir lot), and local battery e-rickshaws shuttle pilgrims directly to Banke Bihari and Nidhivan entrances.")
        ]
    }
}

AYODHYA_FAQS = [
    ("What are the verified Ram Mandir Ayodhya darshan timings in 2026–2027?", "Shri Ram Janmabhoomi Mandir opens daily for free general darshan from 07:00 AM to 11:30 AM and 01:35 PM to 09:30 PM (gates close at 10:00 PM). Morning Mangala Aarti is at 4:30 AM and Sandhya Aarti at 7:30 PM."),
    ("What is the recommended sequence of temples to visit in Ayodhya Dham?", "Following Sanatan tradition, begin with a holy dip/achaman at Saryu Ghat (Ram Ki Paidi), seek blessings at Hanuman Garhi (76 steps), visit Shri Ram Janmabhoomi Mandir, followed by Kanak Bhawan, Dashrath Bhawan, and Nageshwarnath Temple."),
    ("How far is Ayodhya Airport (AYJ) and Railway Station from Ram Mandir?", "Maharishi Valmiki International Airport (AYJ) is ~8.5 to 10 km (20 mins by cab) from Ram Mandir, while Ayodhya Dham Junction (AY) is just 1.2 km (5–7 mins by e-rickshaw).")
]

def build_aeo_block(quick_answer, table_title, rows):
    rows_html = "\n".join([
        f"""            <tr style="border-bottom: 1px solid #f0e4d4;">
              <td style="padding: 10px 14px;"><strong>{c1}</strong></td>
              <td style="padding: 10px 14px;">{c2}</td>
              <td style="padding: 10px 14px;">{c3}</td>
            </tr>""" for c1, c2, c3 in rows
    ])
    return f"""
      <!-- AEO Direct Answer Inverted Pyramid Box -->
      <div style="background: #FFF9F0; border-left: 5px solid var(--saffron); padding: 18px 24px; border-radius: 0 10px 10px 0; margin-bottom: 26px;">
        <p style="margin: 0; font-size: 1.05rem; line-height: 1.75; color: #2D241E;">
          <strong>Quick Answer:</strong> {quick_answer}
        </p>
      </div>
      <!-- AEO Semantic HTML Schedule & Key Facts Table -->
      <div style="background: #FFF9F0; padding: 20px 24px; border-radius: 12px; border: 1px solid #e5d5c3; margin-bottom: 30px; overflow-x: auto;">
        <h3 style="color: var(--maroon); margin-top: 0; margin-bottom: 12px; font-size: 1.25rem;">🕐 {table_title}</h3>
        <table style="width: 100%; border-collapse: collapse; font-size: 0.96rem; text-align: left; background: #fff; border: 1px solid #e5d5c3;">
          <thead>
            <tr style="background: #f9efe1; color: #7A1C1C; border-bottom: 2px solid #DD7A1F;">
              <th style="padding: 10px 14px;">Sacred Site / Temple</th>
              <th style="padding: 10px 14px;">Verified Timings / Access</th>
              <th style="padding: 10px 14px;">Entry / Practical Note</th>
            </tr>
          </thead>
          <tbody>
{rows_html}
          </tbody>
        </table>
      </div>"""

def build_faq_section_and_schema(faqs):
    faq_html = "\n".join([
        f"""        <details style="background: #FFFDF8; border: 1px solid #e5d5c3; border-radius: 8px; padding: 14px 18px;" {"open" if i == 0 else ""}>
          <summary style="font-weight: 700; color: #7A1C1C; cursor: pointer;">{q}</summary>
          <p style="margin: 10px 0 0; font-size: 0.98rem; line-height: 1.65; color: #444;">{a}</p>
        </details>""" for i, (q, a) in enumerate(faqs)
    ])
    visual_sec = f"""
    <!-- Visual FAQ Section (1:1 Schema Match) -->
    <section style="margin-bottom: 45px;">
      <h2 style="color: var(--maroon); font-size: 1.85rem; border-bottom: 2px solid var(--gold-soft); padding-bottom: 10px; margin-bottom: 20px;">Frequently Asked Questions</h2>
      <div style="display: grid; gap: 14px;">
{faq_html}
      </div>
    </section>
"""
    faq_json = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": htmllib.unescape(q),
                "acceptedAnswer": {"@type": "Answer", "text": htmllib.unescape(a)}
            } for q, a in faqs
        ]
    }
    schema_tag = f'<script type="application/ld+json">\n{json.dumps(faq_json, indent=2, ensure_ascii=False)}\n</script>\n'
    return visual_sec, schema_tag

def main():
    updated = 0
    # 1. Upgrade 7 city guides
    for fname, cfg in GUIDE_UPGRADES.items():
        path = os.path.join(ROOT_DIR, fname)
        with open(path, "r", encoding="utf-8") as f:
            html = f.read()

        # Override title if broken/clipped
        if "title_override" in cfg:
            t = cfg["title_override"]
            html = re.sub(r"<title>.*?</title>", f"<title>{t}</title>", html, count=1, flags=re.S | re.I)
            html = re.sub(r'(<meta\s+property="og:title"\s+content=")[^"]*(")', rf'\1{t}\2', html, count=1)
            html = re.sub(r'(<meta\s+name="twitter:title"\s+content=")[^"]*(")', rf'\1{t}\2', html, count=1)

        # Fix city hero background image & og:image from generic ram-mandir.webp to actual city image
        hero_img = cfg["hero_img"]
        html = html.replace("url('assets/destinations/ram-mandir.webp')", f"url('{hero_img}')")
        html = html.replace('<meta property="og:image" content="https://www.ayodhyadharshan.com/assets/destinations/ram-mandir.webp">', f'<meta property="og:image" content="https://www.ayodhyadharshan.com/{hero_img}">')

        # Inject AEO Quick Answer + Table if missing
        if "<table" not in html:
            aeo_block = build_aeo_block(cfg["quick_answer"], cfg["table_title"], cfg["rows"])
            marker = '<div class="guide-intro" style="font-size: 1.18rem; line-height: 1.85; color: #2D241E; margin-bottom: 50px;">'
            if marker in html:
                html = html.replace(marker, marker + aeo_block, 1)

        # Inject FAQ section + JSON-LD + Tour Package button in CTA banner
        if '"FAQPage"' not in html:
            vis_faq, schema_faq = build_faq_section_and_schema(cfg["faqs"])
            cta_marker = "<!-- Bottom CTA Banner"
            if cta_marker in html:
                html = html.replace(cta_marker, vis_faq + "\n    " + cta_marker, 1)
            head_end = html.find("</head>")
            if head_end != -1:
                html = html[:head_end] + schema_faq + html[head_end:]

        # Add commercial Tour Package CTA button inside the CTA banner if not already linking to package_url
        if cfg["package_url"] not in html:
            pkg_btn = f"""<div style="display:flex; gap:14px; justify-content:center; flex-wrap:wrap;">
        <a href="{cfg['package_url']}" class="btn btn-primary" style="background: #7A1C1C; color: #FFF; font-weight: 700; padding: 16px 28px; font-size: 1.08rem; border: none; border-radius: 30px; display: inline-flex; align-items: center; gap: 10px; text-decoration: none; box-shadow: 0 6px 20px rgba(122, 28, 28, 0.3);">
          <span>{cfg['package_label']}</span>
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" style="width: 18px; height: 18px;"><path d="M5 12h14M13 6l6 6-6 6"/></svg>
        </a>"""
            # Wrap existing blog button
            btn_m = re.search(r'(<a href="blog[^"]*" class="btn btn-primary"[^>]*>.*?</a>)', html, re.S)
            if btn_m:
                old_btn = btn_m.group(1)
                sec_btn = old_btn.replace('class="btn btn-primary"', 'class="btn btn-ghost"').replace('background: #7A1C1C; color: #FFF;', 'border: 2px solid #7A1C1C; color: #7A1C1C;')
                html = html.replace(old_btn, pkg_btn + "\n        " + sec_btn + "\n      </div>", 1)

        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
        updated += 1
        print(f"✅ Upgraded city guide with AEO + Table + FAQPage + CTA: {fname}")

    # 2. Add FAQPage + visual FAQs to ayodhya-guide.html too
    ag_path = os.path.join(ROOT_DIR, "ayodhya-guide.html")
    with open(ag_path, "r", encoding="utf-8") as f:
        ag = f.read()
    if '"FAQPage"' not in ag:
        vis_faq, schema_faq = build_faq_section_and_schema(AYODHYA_FAQS)
        ag = ag.replace("<!-- Bottom CTA Banner", vis_faq + "\n    <!-- Bottom CTA Banner", 1)
        head_end = ag.find("</head>")
        ag = ag[:head_end] + schema_faq + ag[head_end:]
        with open(ag_path, "w", encoding="utf-8") as f:
            f.write(ag)
        updated += 1
        print("✅ Added FAQPage & Visual FAQs to: ayodhya-guide.html")

    print(f"🎉 Total guides upgraded cleanly: {updated}")

if __name__ == "__main__":
    main()
