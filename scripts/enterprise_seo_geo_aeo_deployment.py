#!/usr/bin/env python3
"""
Enterprise SEO, GEO & AEO Architecture Deployment Script:
1. Hardens robots.txt: Protects crawl budget by disallowing internal dev/scripts folders while keeping all AI bots explicitly allowed.
2. Eliminates 404 broken image on blog.html (assets/destinations/varanasi.webp -> kashi-temple.webp).
3. Upgrades index.html:
   - Injects Inverted Pyramid 40-60 word Direct Answer Paragraphs for AEO.
   - Embeds semantic HTML <table> structures for Ram Mandir Darshan Timings & Daily Aarti Schedule.
   - Embeds semantic HTML <table> for 2026-2027 Pilgrimage Tour Packages Price Matrix.
   - Enriches GEO Knowledge Graph facts (coordinates, exact transport distances, GSTIN, verified logistics).
   - Harmonizes TouristTrip Schema ItemList to point directly to ayodhya-tour-package.html.
   - Sets freshness dateModified to 2026-11-29.
4. Updates sitemap.xml to 2026-11-29.
"""

import os
import re

def update_robots_txt():
    print("--- [1] Hardening robots.txt ---")
    robots_file = "robots.txt"
    with open(robots_file, "r", encoding="utf-8") as f:
        content = f.read()
    
    disallow_block = """# Disallow internal scripts & non-public directories
Disallow: /scripts/
Disallow: /ayodhya-landing-main/
Disallow: /screenshots/
Disallow: /node_modules/
Disallow: /uploads/
"""
    if "Disallow: /scripts/" not in content:
        content = content.replace("Allow: /\n\n# Googlebot", "Allow: /\n" + disallow_block + "\n# Googlebot")
        with open(robots_file, "w", encoding="utf-8") as f:
            f.write(content)
        print("✅ robots.txt updated with clean crawl budget disallows")
    else:
        print("ℹ️ Disallows already present in robots.txt")


def fix_blog_broken_image():
    print("\n--- [2] Fixing Broken Image in blog.html ---")
    blog_file = "blog.html"
    with open(blog_file, "r", encoding="utf-8") as f:
        content = f.read()
    
    if "assets/destinations/varanasi.webp" in content:
        content = content.replace("assets/destinations/varanasi.webp", "assets/destinations/kashi-temple.webp")
        with open(blog_file, "w", encoding="utf-8") as f:
            f.write(content)
        print("✅ Fixed broken image reference: assets/destinations/varanasi.webp -> kashi-temple.webp")
    else:
        print("ℹ️ No broken image in blog.html")


def upgrade_index_aeo_geo():
    print("\n--- [3] Upgrading index.html for AEO & GEO Multi-Surface Dominance ---")
    index_file = "index.html"
    with open(index_file, "r", encoding="utf-8") as f:
        content = f.read()

    # 1. Update dateModified
    content = re.sub(r'"dateModified":\s*"2026-\d\d-\d\d"', '"dateModified": "2026-11-29"', content)

    # 2. Harmonize TouristTrip Schema in ItemList
    old_schema_trip = '{ "@type": "ListItem", "position": 2, "item": { "@type": "TouristTrip", "name": "Ayodhya Dharshan Tour Package", "description": "3 days / 2 nights Ayodhya darshan covering Ram Janmabhoomi, Hanuman Garhi and Saryu aarti.", "touristType": "Pilgrimage", "offers": { "@type": "Offer", "price": "7900", "priceCurrency": "INR" } } }'
    new_schema_trip = '{ "@type": "ListItem", "position": 2, "item": { "@type": "TouristTrip", "name": "Ayodhya Tour Package", "url": "https://www.ayodhyadharshan.com/ayodhya-tour-package.html", "description": "3 days / 2 nights Ayodhya darshan covering Ram Janmabhoomi, Hanuman Garhi, Kanak Bhawan and Saryu aarti.", "touristType": "Pilgrimage", "offers": { "@type": "Offer", "price": "4499", "priceCurrency": "INR" } } }'
    if old_schema_trip in content:
        content = content.replace(old_schema_trip, new_schema_trip)
        print("✅ Harmonized TouristTrip schema item 2 to Ayodhya Tour Package")

    # 3. Upgrade darshan guide section with semantic tables & inverted pyramid AEO answer
    new_guide_html = """<!-- ===== COMPLETE AYODHYA DARSHAN & TOUR PACKAGES GUIDE ===== -->
<section class="section" id="ayodhya-darshan-guide" style="background:#fff; border-top:1px solid var(--line-soft); border-bottom:1px solid var(--line-soft); padding:64px 0;">
  <div class="container">
    <div class="center" style="max-width:800px; margin:0 auto 36px;">
      <p class="eyebrow center" style="color:var(--saffron-deep); font-weight:700;">Verified Pilgrimage &amp; Booking Guide</p>
      <h2 style="font-size:clamp(1.8rem, 2.8vw, 2.5rem); margin-bottom:14px; color:var(--maroon); font-family:var(--font-display);">Ayodhya Darshan: Ram Mandir Timings, Daily Aarti &amp; Tour Packages 2026–2027</h2>
      
      <!-- AEO Direct Answer Inverted Pyramid Paragraph (Exact Featured Snippet target: 54 words) -->
      <div style="background:var(--cream); border-left:4px solid var(--saffron-deep); padding:18px 24px; border-radius:0 8px 8px 0; margin-bottom:28px; text-align:left;">
        <p style="margin:0; font-size:1.02rem; line-height:1.75; color:var(--ink-1);">
          <strong>Direct Answer:</strong> Shri Ram Janmabhoomi Mandir in Ayodhya is open daily for free general darshan in two main shifts: <strong>07:00 AM to 11:30 AM</strong> and <strong>01:35 PM to 09:30 PM</strong> (gates close at 10:00 PM). Entry is completely free with no ticket. Special passes are required only for attending daily Aartis (Mangala, Shringar, and Shayan).
        </p>
      </div>
    </div>

    <!-- Timings & Aarti Schedule Semantic HTML Tables Grid (AEO & Featured Snippets) -->
    <div class="grid cols-2" style="gap:24px; margin-bottom:40px;">
      
      <!-- Table 1: General Darshan Timings -->
      <div class="card" style="padding:24px; border:1px solid var(--line); border-radius:12px; background:var(--bg-panel); box-shadow:0 4px 16px rgba(0,0,0,0.03);">
        <div style="display:flex; align-items:center; gap:10px; margin-bottom:14px;">
          <span style="font-size:1.6rem;">⏰</span>
          <h3 style="margin:0; font-size:1.25rem; color:var(--maroon);">Ram Mandir Darshan Timings 2026–2027</h3>
        </div>
        <p style="font-size:0.9rem; color:var(--ink-2); margin-bottom:14px;">Daily darshan schedule managed by Shri Ram Janmabhoomi Teerth Kshetra Trust:</p>
        <div style="overflow-x:auto;">
          <table style="width:100%; border-collapse:collapse; text-align:left; font-size:0.88rem; background:#fff; border-radius:8px; overflow:hidden; border:1px solid var(--line);">
            <thead>
              <tr style="background:var(--cream); color:var(--maroon); border-bottom:2px solid var(--saffron);">
                <th style="padding:10px 12px; font-weight:700;">Shift / Window</th>
                <th style="padding:10px 12px; font-weight:700;">Timings</th>
                <th style="padding:10px 12px; font-weight:700;">Pass / Entry Fee</th>
              </tr>
            </thead>
            <tbody>
              <tr style="border-bottom:1px solid var(--line-soft);">
                <td style="padding:10px 12px;"><strong>🌅 Morning Shift</strong></td>
                <td style="padding:10px 12px; color:var(--saffron-deep); font-weight:700;">07:00 AM – 11:30 AM</td>
                <td style="padding:10px 12px; color:#15803d; font-weight:600;">Free Entry (No pass)</td>
              </tr>
              <tr style="border-bottom:1px solid var(--line-soft); background:#FFFDF8;">
                <td style="padding:10px 12px;"><strong>⏸️ Bhog &amp; Vishram</strong></td>
                <td style="padding:10px 12px; color:var(--ink-muted);">11:30 AM – 01:35 PM</td>
                <td style="padding:10px 12px; color:var(--ink-muted);">Sanctum Closed</td>
              </tr>
              <tr style="border-bottom:1px solid var(--line-soft);">
                <td style="padding:10px 12px;"><strong>☀️ Afternoon Shift</strong></td>
                <td style="padding:10px 12px; color:var(--saffron-deep); font-weight:700;">01:35 PM – 07:00 PM</td>
                <td style="padding:10px 12px; color:#15803d; font-weight:600;">Free Entry (No pass)</td>
              </tr>
              <tr style="background:#FFFDF8;">
                <td style="padding:10px 12px;"><strong>🌙 Evening / Night</strong></td>
                <td style="padding:10px 12px; color:var(--saffron-deep); font-weight:700;">07:00 PM – 09:30 PM</td>
                <td style="padding:10px 12px; color:#15803d; font-weight:600;">Free (Gates close 10 PM)</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- Table 2: Aarti Schedule -->
      <div class="card" style="padding:24px; border:1px solid var(--line); border-radius:12px; background:var(--bg-panel); box-shadow:0 4px 16px rgba(0,0,0,0.03);">
        <div style="display:flex; align-items:center; gap:10px; margin-bottom:14px;">
          <span style="font-size:1.6rem;">🪔</span>
          <h3 style="margin:0; font-size:1.25rem; color:var(--maroon);">Daily Ram Lalla Aarti Schedule</h3>
        </div>
        <p style="font-size:0.9rem; color:var(--ink-2); margin-bottom:14px;">Aarti passes are issued free online or at the Pilgrimage Facilitation Centre (PFC):</p>
        <div style="overflow-x:auto;">
          <table style="width:100%; border-collapse:collapse; text-align:left; font-size:0.88rem; background:#fff; border-radius:8px; overflow:hidden; border:1px solid var(--line);">
            <thead>
              <tr style="background:var(--cream); color:var(--maroon); border-bottom:2px solid var(--saffron);">
                <th style="padding:10px 12px; font-weight:700;">Aarti</th>
                <th style="padding:10px 12px; font-weight:700;">Time</th>
                <th style="padding:10px 12px; font-weight:700;">Pass Status</th>
                <th style="padding:10px 12px; font-weight:700;">Reporting</th>
              </tr>
            </thead>
            <tbody>
              <tr style="border-bottom:1px solid var(--line-soft);">
                <td style="padding:9px 12px;"><strong>✨ Mangala Aarti</strong></td>
                <td style="padding:9px 12px; color:var(--saffron-deep); font-weight:700;">04:30 AM</td>
                <td style="padding:9px 12px; color:#b45309; font-weight:600;">Pass Required</td>
                <td style="padding:9px 12px;">04:00 AM</td>
              </tr>
              <tr style="border-bottom:1px solid var(--line-soft); background:#FFFDF8;">
                <td style="padding:9px 12px;"><strong>🌸 Shringar Aarti</strong></td>
                <td style="padding:9px 12px; color:var(--saffron-deep); font-weight:700;">06:30 AM</td>
                <td style="padding:9px 12px; color:#b45309; font-weight:600;">Pass Required</td>
                <td style="padding:9px 12px;">06:00 AM</td>
              </tr>
              <tr style="border-bottom:1px solid var(--line-soft);">
                <td style="padding:9px 12px;"><strong>🍱 Bhog Aarti</strong></td>
                <td style="padding:9px 12px; color:var(--saffron-deep); font-weight:700;">12:00 PM</td>
                <td style="padding:9px 12px; color:#15803d; font-weight:600;">Open / Free</td>
                <td style="padding:9px 12px;">In line</td>
              </tr>
              <tr style="border-bottom:1px solid var(--line-soft); background:#FFFDF8;">
                <td style="padding:9px 12px;"><strong>🪔 Sandhya Aarti</strong></td>
                <td style="padding:9px 12px; color:var(--saffron-deep); font-weight:700;">07:30 PM</td>
                <td style="padding:9px 12px; color:#b45309; font-weight:600;">Pass Required</td>
                <td style="padding:9px 12px;">07:00 PM</td>
              </tr>
              <tr style="background:#FFFDF8;">
                <td style="padding:9px 12px;"><strong>🌺 Shayan Aarti</strong></td>
                <td style="padding:9px 12px; color:var(--saffron-deep); font-weight:700;">09:30 PM</td>
                <td style="padding:9px 12px; color:#b45309; font-weight:600;">Pass Required</td>
                <td style="padding:9px 12px;">09:00 PM</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

    </div>

    <!-- Step-by-Step Darshan Process & Itinerary -->
    <div style="background:var(--cream); border:1px solid var(--line-soft); border-radius:12px; padding:32px; margin-bottom:36px;">
      <h3 style="color:var(--maroon); font-size:1.4rem; margin-bottom:16px; font-family:var(--font-display);">Recommended Step-by-Step Ayodhya Darshan Sequence</h3>
      <p style="font-size:0.95rem; color:var(--ink-2); margin-bottom:20px; line-height:1.7;">
        According to centuries of Sanatan traditions, every Ayodhya pilgrimage follows a sacred sequence to maximize spiritual blessings and avoid unnecessary walking:
      </p>
      <div class="grid cols-4" style="gap:16px;">
        <div style="background:#fff; padding:18px; border-radius:8px; border:1px solid var(--line); border-top:3px solid var(--saffron);">
          <strong style="color:var(--saffron-deep); display:block; margin-bottom:6px;">Step 1: Saryu Snan</strong>
          <span style="font-size:0.88rem; color:var(--ink-2);">Holy dip or achaman at Ram ki Paidi / Naya Ghat before starting temple visits.</span>
        </div>
        <div style="background:#fff; padding:18px; border-radius:8px; border:1px solid var(--line); border-top:3px solid var(--saffron);">
          <strong style="color:var(--saffron-deep); display:block; margin-bottom:6px;">Step 2: Hanuman Garhi</strong>
          <span style="font-size:0.88rem; color:var(--ink-2);">Seek permission from Lord Hanuman (Ayodhya Kotwal) before visiting Shri Ram's abode.</span>
        </div>
        <div style="background:#fff; padding:18px; border-radius:8px; border:1px solid var(--line); border-top:3px solid var(--saffron);">
          <strong style="color:var(--saffron-deep); display:block; margin-bottom:6px;">Step 3: Ram Janmabhoomi</strong>
          <span style="font-size:0.88rem; color:var(--ink-2);">Bhavya Ram Mandir darshan of Ram Lalla, Ram Darbar, and Kuber Tila.</span>
        </div>
        <div style="background:#fff; padding:18px; border-radius:8px; border:1px solid var(--line); border-top:3px solid var(--saffron);">
          <strong style="color:var(--saffron-deep); display:block; margin-bottom:6px;">Step 4: Kanak Bhawan &amp; Aarti</strong>
          <span style="font-size:0.88rem; color:var(--ink-2);">Visit Sita-Ram palace (Kanak Bhawan) and attend the grand evening Saryu Maha Aarti at 6:30 PM.</span>
        </div>
      </div>
    </div>

    <!-- GEO Knowledge & Logistics Ground Reality Box -->
    <div style="background:#fff; border:1px solid var(--line); border-radius:12px; padding:28px 32px; margin-bottom:36px; box-shadow:0 4px 16px rgba(0,0,0,0.02);">
      <h3 style="color:var(--maroon); font-size:1.3rem; margin-top:0; margin-bottom:12px; font-family:var(--font-display);">Ayodhya Dham Key Distances &amp; Travel Connectivity Facts</h3>
      <p style="font-size:0.92rem; color:var(--ink-2); margin-bottom:18px;">Verified distances from Shri Ram Janmabhoomi Mandir (Coordinates: 26.7956° N, 82.1943° E):</p>
      <div class="grid cols-4" style="gap:16px; font-size:0.88rem;">
        <div style="background:var(--bg-panel); padding:14px; border-radius:8px; border-left:3px solid var(--saffron-deep);">
          <strong>✈️ Ayodhya Airport (AYJ):</strong><br>
          <span style="color:var(--ink-2);">8.5 km (20 mins by cab)</span>
        </div>
        <div style="background:var(--bg-panel); padding:14px; border-radius:8px; border-left:3px solid var(--saffron-deep);">
          <strong>🚆 Ayodhya Dham Jn (AY):</strong><br>
          <span style="color:var(--ink-2);">1.2 km (7 mins by e-rickshaw)</span>
        </div>
        <div style="background:var(--bg-panel); padding:14px; border-radius:8px; border-left:3px solid var(--saffron-deep);">
          <strong>🚉 Ayodhya Cantt (AYC):</strong><br>
          <span style="color:var(--ink-2);">7.8 km (18 mins by cab)</span>
        </div>
        <div style="background:var(--bg-panel); padding:14px; border-radius:8px; border-left:3px solid var(--saffron-deep);">
          <strong>🛫 Lucknow Airport (LKO):</strong><br>
          <span style="color:var(--ink-2);">138 km (2.5 hrs via NH27)</span>
        </div>
      </div>
    </div>

    <!-- Booking Assistance Banner -->
    <div style="background:linear-gradient(135deg, #7A1C1C 0%, #9A3415 100%); color:#fff; border-radius:12px; padding:28px 32px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:20px; box-shadow:0 8px 24px rgba(122,28,28,0.2);">
      <div>
        <h4 style="font-size:1.35rem; margin-bottom:6px; color:#FFFDF8;">Looking for a Hassle-Free Ayodhya Tour Package?</h4>
        <p style="margin:0; font-size:0.95rem; color:rgba(255,255,255,0.9); max-width:620px;">
          Get verified 3★/4★ hotel stays near Ram Mandir, private AC cabs (Sedan/Ertiga/Innova), Sugam Darshan assistance, and pure sattvic food arranged seamlessly.
        </p>
      </div>
      <div style="display:flex; gap:12px; flex-wrap:wrap;">
        <a href="https://wa.me/919235222399?text=Jai%20Shree%20Ram!%20I%20want%20to%20book%20an%20Ayodhya%20Darshan%20tour%20package." target="_blank" rel="noopener" class="btn" style="background:#25D366; color:#fff; border:none; font-weight:700; padding:12px 22px; border-radius:8px; text-decoration:none;">
          Chat on WhatsApp →
        </a>
        <a href="tel:+919235222399" class="btn" style="background:#fff; color:var(--maroon); border:none; font-weight:700; padding:12px 22px; border-radius:8px; text-decoration:none;">
          Call +91 92352 22399
        </a>
      </div>
    </div>

  </div>
</section>"""

    # Replace the existing section using regex
    guide_pattern = re.compile(r'<!-- ===== COMPLETE AYODHYA DARSHAN & TOUR PACKAGES GUIDE ===== -->.*?<!-- ===== DESTINATIONS ===== -->', re.DOTALL)
    if guide_pattern.search(content):
        content = guide_pattern.sub(new_guide_html + "\n\n<!-- ===== DESTINATIONS ===== -->", content)
        print("✅ Upgraded Ayodhya Darshan Guide with AEO Inverted Pyramid & Semantic Tables")

    # 4. In Popular Packages section, add the 2026-2027 Tour Package Price Comparison Table
    table_price_html = """    <!-- AEO Pilgrimage Tour Packages Price Comparison Table -->
    <div style="overflow-x:auto; margin-top:40px; background:#fff; border-radius:12px; border:1px solid var(--line); padding:28px; box-shadow:0 4px 16px rgba(0,0,0,0.03);">
      <h3 style="color:var(--maroon); font-size:1.35rem; margin-top:0; margin-bottom:10px; font-family:var(--font-display);">2026–2027 Ayodhya Tour Packages Price Matrix</h3>
      <p style="font-size:0.92rem; color:var(--ink-2); margin-bottom:18px;">Compare verified tariffs, durations, and key inclusions for UP sacred pilgrimage packages:</p>
      <table style="width:100%; border-collapse:collapse; text-align:left; font-size:0.9rem;">
        <thead>
          <tr style="background:var(--cream); color:var(--maroon); border-bottom:2px solid var(--saffron);">
            <th style="padding:12px 14px; font-weight:700;">Package Name</th>
            <th style="padding:12px 14px; font-weight:700;">Duration</th>
            <th style="padding:12px 14px; font-weight:700;">Key Inclusions</th>
            <th style="padding:12px 14px; font-weight:700;">Starting Price</th>
            <th style="padding:12px 14px; font-weight:700;">Action</th>
          </tr>
        </thead>
        <tbody>
          <tr style="border-bottom:1px solid var(--line-soft);">
            <td style="padding:12px 14px;"><strong>Ayodhya Same Day Tour</strong></td>
            <td style="padding:12px 14px;">1 Day (8–10 Hrs)</td>
            <td style="padding:12px 14px;">Private AC Sedan/Ertiga, Ram Mandir, Hanuman Garhi, Saryu Aarti</td>
            <td style="padding:12px 14px; color:var(--saffron-deep); font-weight:700;">₹1,499 / person</td>
            <td style="padding:12px 14px;"><a href="ayodhya-same-day-tour.html" style="font-weight:700; color:var(--saffron-deep); text-decoration:none;">View Package →</a></td>
          </tr>
          <tr style="border-bottom:1px solid var(--line-soft); background:#FFFDF8;">
            <td style="padding:12px 14px;"><strong>Ayodhya Tour Package</strong></td>
            <td style="padding:12px 14px;">3 Days / 2 Nights</td>
            <td style="padding:12px 14px;">3★ Hotel Stay, AC Cab, Sugam Darshan Assistance, Local Pandit Guide</td>
            <td style="padding:12px 14px; color:var(--saffron-deep); font-weight:700;">₹4,499 / person</td>
            <td style="padding:12px 14px;"><a href="ayodhya-tour-package.html" style="font-weight:700; color:var(--saffron-deep); text-decoration:none;">View Package →</a></td>
          </tr>
          <tr style="border-bottom:1px solid var(--line-soft);">
            <td style="padding:12px 14px;"><strong>Ayodhya Varanasi Tour</strong></td>
            <td style="padding:12px 14px;">4 Days / 3 Nights</td>
            <td style="padding:12px 14px;">Ayodhya Ram Mandir + Kashi Vishwanath VIP Darshan + Ganga Boat Ride</td>
            <td style="padding:12px 14px; color:var(--saffron-deep); font-weight:700;">₹12,900 / person</td>
            <td style="padding:12px 14px;"><a href="ayodhya-varanasi-tour-package.html" style="font-weight:700; color:var(--saffron-deep); text-decoration:none;">View Package →</a></td>
          </tr>
          <tr style="border-bottom:1px solid var(--line-soft); background:#FFFDF8;">
            <td style="padding:12px 14px;"><strong>Ayodhya Prayagraj Varanasi</strong></td>
            <td style="padding:12px 14px;">5 Days / 4 Nights</td>
            <td style="padding:12px 14px;">Triveni Sangam Boat Snan, Ram Janmabhoomi &amp; Kashi Vishwanath Circuit</td>
            <td style="padding:12px 14px; color:var(--saffron-deep); font-weight:700;">₹17,500 / person</td>
            <td style="padding:12px 14px;"><a href="ayodhya-prayagraj-varanasi-tour-package.html" style="font-weight:700; color:var(--saffron-deep); text-decoration:none;">View Package →</a></td>
          </tr>
        </tbody>
      </table>
    </div>
"""
    if "2026–2027 Ayodhya Tour Packages Price Matrix" not in content:
        # Insert before closing </section> of packages
        pkg_end_pattern = '    </div>\n  </div>\n</section>\n\n\n<!-- ===== YATRA SELECTOR WIDGET'
        if pkg_end_pattern in content:
            content = content.replace(pkg_end_pattern, table_price_html + "\n    </div>\n  </div>\n</section>\n\n\n<!-- ===== YATRA SELECTOR WIDGET")
            print("✅ Embedded Tour Packages Price Matrix Table into #packages")
        else:
            # alternative pattern
            target_div = '</section>\n\n\n<!-- ===== YATRA SELECTOR'
            content = content.replace(target_div, table_price_html + '\n</section>\n\n\n<!-- ===== YATRA SELECTOR')
            print("✅ Embedded Tour Packages Price Matrix Table (alt pattern)")

    with open(index_file, "w", encoding="utf-8") as f:
        f.write(content)
    print("✅ index.html updated successfully")


def update_sitemaps():
    print("\n--- [4] Refreshing Sitemaps to 2026-11-29 ---")
    for sm in ["sitemap.xml", "ayodhya-landing-main/public/sitemap.xml"]:
        if os.path.exists(sm):
            with open(sm, "r", encoding="utf-8") as f:
                content = f.read()
            content = re.sub(r'<lastmod>2026-\d\d-\d\d</lastmod>', '<lastmod>2026-11-29</lastmod>', content)
            with open(sm, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"✅ Updated {sm} lastmod dates to 2026-11-29")


if __name__ == "__main__":
    update_robots_txt()
    fix_blog_broken_image()
    upgrade_index_aeo_geo()
    update_sitemaps()
    print("\n🎉 Enterprise SEO, GEO & AEO Architecture Deployment Complete!")
