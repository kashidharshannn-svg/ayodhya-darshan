import os
import json
import html as htmllib

ROOT_DIR = "/Users/rishabhjaiswal/ayodhya-darshan"

PAGES = [
    {
        "filename": "pune-to-ayodhya-tour-package.html",
        "title": "Pune to Ayodhya Tour Package 2026: Flights, Cabs & Darshan",
        "desc": "Book Pune to Ayodhya trip package from ₹7,900/person: PNQ flights or train support, 3★ hotels, AC cab, Ram Mandir VIP darshan, Kashi & Prayagraj.",
        "keywords": "pune to ayodhya tour package, pune to ayodhya trip package, ayodhya trip package from pune, pune to ayodhya tour package price, varanasi ayodhya prayagraj tour package from pune, kashi ayodhya tour package from pune, ayodhya package from pune",
        "schema_name": "Pune to Ayodhya Tour Package",
        "eyebrow": "Pune & Western Maharashtra Special Pilgrim Package",
        "h1_main": "Pune to Ayodhya Tour Package 2026",
        "h1_sub": "PNQ Flight / Train Transfers, Ram Mandir VIP Darshan &amp; Kashi",
        "lead": "Plan a peaceful 3 to 5-day pilgrimage from Pune to Ayodhya Dham. Includes flight/train assistance from Pune (PNQ/Pune Jn), 3★/4★ hotels near Ram Mandir, private AC cabs, and Sugam VIP darshan help.",
        "direct_answer": "Pune to Ayodhya tour packages start from ₹7,900 per person (3-Day local Ayodhya stay, AC cab &amp; Sugam darshan support) up to ₹24,900 per person (all-inclusive PNQ flight circuit covering Ayodhya, Prayagraj Sangam &amp; Kashi Vishwanath). Direct IndiGo flights from Pune (PNQ) to Ayodhya (AYJ) or Lucknow (LKO) take 2 hours 15 minutes.",
        "price_min": "7900",
        "review_count": "134",
        "tier1_label": "Rail / Economy Yatra",
        "tier1_name": "Budget Pune Package",
        "tier1_price": "₹7,900",
        "tier1_desc": "Includes Pune train booking assistance, neat hotels near Ram Mandir, private AC Sedan sightseeing &amp; Saryu Aarti.",
        "tier2_label": "Comfort AC Circuit",
        "tier2_name": "Standard Ayodhya + Kashi",
        "tier2_price": "₹13,900",
        "tier2_desc": "Most booked! 3★ hotels near temples, private AC Ertiga/Dzire, Sugam VIP entry help &amp; Prayagraj Sangam extension option.",
        "tier3_label": "Luxury Flight Yatra",
        "tier3_name": "Premium PNQ Flight Tier",
        "tier3_price": "₹24,900",
        "tier3_desc": "Includes PNQ-AYJ/LKO flight support, 4★ boutique hotels, Innova Crysta cab, wheelchair/senior care &amp; Marathi/Hindi guide.",
        "transit_heading": "How to Reach Ayodhya from Pune (Flight, Train &amp; Kashi Circuit)",
        "transit_intro": "Devotees from Pune, Pimpri-Chinchwad, Satara, and Kolhapur have fast daily air and superfast rail connections to Ayodhya Dham:",
        "cards": [
            ("✈️ Pune (PNQ) to Ayodhya / Lucknow Flights", "Fly non-stop or 1-stop from Pune Lohegaon Airport (PNQ) to Maharishi Valmiki Airport Ayodhya (AYJ) or Lucknow Airport (LKO) in ~2 hrs 15 mins. Our AC chauffeur picks you up directly at arrival for a 20-minute (AYJ) or 2.5-hour (LKO) drive to your temple hotel.", "Flight Time: ~2h 15m | Airport Pickup Included"),
            ("🚆 Direct Trains from Pune Junction", "Travel directly aboard the 11407 Pune–Lucknow Express or board frequent superfast connections via Manmad/Jhansi (including 12103 Pune–Lucknow SF Express) with confirmed private cab pickup from Lucknow/Ayodhya Dham Junction (AY).", "Comfort Tip: Book 2AC / 3AC 60 days ahead for weekend rushes"),
            ("🕉️ Combined Pune – Ayodhya – Kashi – Prayagraj", "Make the most of your pilgrimage with our 5-Day Triveni &amp; Kashi package: arrive in Ayodhya (Day 1–2), bathe at Prayagraj Triveni Sangam (Day 3), attend Varanasi Kashi Vishwanath &amp; Ganga Aarti (Day 4–5), and fly VNS ➔ PNQ back to Pune.", "Best Value: Saves extra flight legs &amp; cab costs")
        ],
        "itinerary": [
            ("Day 1 — Pune Departure, Ayodhya Arrival &amp; Saryu Aarti", "PNQ Flight / Train Arrival &amp; Ram Ki Paidi", "Pickup from Ayodhya Airport (AYJ), Ayodhya Dham Station, or Lucknow Airport (LKO). Hotel check-in and fresh-up. Evening holy visit to Naya Ghat &amp; Ram Ki Paidi for the grand Saryu Maha Aarti."),
            ("Day 2 — Hanuman Garhi, Ram Mandir Darshan &amp; Kanak Bhawan", "Core Ayodhya Temple Circuit", "Begin at Hanuman Garhi blessings, followed by guided Sugam/General darshan at Shri Ram Janmabhoomi Mandir. Afternoon visit to Kanak Bhawan, Dashrath Mahal, and Nageshwarnath Temple."),
            ("Day 3 — Guptar Ghat Sightseeing / Optional Kashi–Prayag Extension", "Morning Devotion &amp; Onward Journey", "Visit Guptar Ghat &amp; Mani Parvat. Check out for your return Pune transfer — or continue smoothly via AC cab to Prayagraj Sangam and Kashi Vishwanath (Varanasi) in our 5-Day circuit.")
        ],
        "faqs": [
            ("What is the Pune to Ayodhya tour package price?", "Pune to Ayodhya tour packages start from ₹7,900 per person for local hotel stays, private AC cab, and guided darshan. Multi-city 5-Day Varanasi Prayagraj Ayodhya packages from Pune start around ₹15,500 per person, and direct PNQ flight-inclusive packages start near ₹24,900."),
            ("How can Pune pilgrims combine Kashi and Prayagraj with Ayodhya?", "Most families from Pune choose our 4 Nights / 5 Days holy trinity route: land at Ayodhya (AYJ) or Lucknow (LKO), complete 2 days in Ayodhya, drive 3.5 hours to Prayagraj Triveni Sangam, continue to Varanasi for Kashi Vishwanath VIP darshan, and fly back directly from Varanasi Airport (VNS) to Pune (PNQ)."),
            ("Do you provide Marathi-speaking local coordination &amp; senior care?", "Yes! We arrange experienced Hindi/Marathi-friendly guides, wheelchair &amp; golf cart assistance at Ram Mandir, pure vegetarian/sattvic meals, and lift-equipped hotels near Janmabhoomi Path for elderly parents travelling from Pune.")
        ]
    },
    {
        "filename": "nagpur-to-ayodhya-tour-package.html",
        "title": "Nagpur to Ayodhya Tour Package 2026: Train, Flight &amp; Cabs",
        "desc": "Book Nagpur to Ayodhya tour packages from ₹6,900/person: NAG flights or rail support, 3★ hotels near Ram Mandir, private AC cabs &amp; VIP darshan.",
        "keywords": "nagpur to ayodhya tour package, ayodhya tour packages from nagpur, nagpur to ayodhya package by train, nagpur to ayodhya flight package, nagpur to ayodhya varanasi prayagraj package",
        "schema_name": "Nagpur to Ayodhya Tour Package",
        "eyebrow": "Nagpur &amp; Vidarbha Special Pilgrim Package",
        "h1_main": "Nagpur to Ayodhya Tour Package 2026",
        "h1_sub": "Zero-Hassle Vidarbha Trains, Flights &amp; Ram Mandir Darshan",
        "lead": "Book comfortable 3 to 5-day pilgrimage packages from Nagpur to Ayodhya Dham. Seamless flight/train coordination from Nagpur (NAG), verified 3★ hotels, private AC cabs, and guided VIP darshan.",
        "direct_answer": "Nagpur to Ayodhya tour packages start from ₹6,900 per person for 3-day Ayodhya local hotels, private AC cab transfers, and Ram Mandir Sugam darshan assistance. Devotees from Nagpur travel conveniently via direct flights to Lucknow/Varanasi or direct express trains to Ayodhya, Prayagraj, and Kashi.",
        "price_min": "6900",
        "review_count": "89",
        "tier1_label": "Rail / Economy Yatra",
        "tier1_name": "Budget Nagpur Package",
        "tier1_price": "₹6,900",
        "tier1_desc": "Train support from Nagpur Junction, neat hotels near Ram Mandir, AC Sedan transfers &amp; Saryu Maha Aarti.",
        "tier2_label": "Comfort AC Circuit",
        "tier2_name": "Standard Ayodhya + Kashi",
        "tier2_price": "₹12,900",
        "tier2_desc": "Most popular for families! 3★ AC hotel stays, private AC cab for Ayodhya, Prayagraj &amp; Kashi + VIP darshan help.",
        "tier3_label": "Premium Flight Tier",
        "tier3_name": "Luxury Flight Yatra",
        "tier3_price": "₹22,500",
        "tier3_desc": "Flight coordination via NAG ➔ LKO/AYJ/VNS, 4★ luxury boutique hotels, Innova Crysta cab &amp; elderly wheelchair care.",
        "transit_heading": "How to Travel from Nagpur to Ayodhya (Flights, Trains &amp; Circuits)",
        "transit_intro": "Pilgrims from Nagpur, Amravati, Wardha, and Chandrapur connect to Ayodhya through multiple fast routes managed end-to-end by our team:",
        "cards": [
            ("✈️ Nagpur (NAG) to Lucknow / Ayodhya / Varanasi", "Short ~1 hr 40 min flights connect Dr. Babasaheb Ambedkar Airport Nagpur (NAG) to Lucknow (LKO) and Varanasi (VNS). Our private AC cab picks your family right outside the terminal for direct transfer to Ayodhya.", "Transfer Time: 2.5 hrs from LKO | 3.5 hrs from VNS"),
            ("🚆 Superfast Trains from Nagpur Junction (NGP)", "Direct rail connectivity via Yesvantpur–Gorakhpur, Yashwantpur–Lucknow, and daily superfast trains toward Prayagraj/Varanasi/Lucknow lets families arrive overnight in complete comfort before joining our waiting AC chauffeur.", "Rail Tip: Prayagraj ➔ Ayodhya ➔ Kashi loop saves 6 hours"),
            ("🕉️ Nagpur ➔ Prayagraj ➔ Ayodhya ➔ Kashi Loop", "Because Nagpur connects closely to Prayagraj &amp; Varanasi by road and rail, our 5-day loop covers Triveni Sangam Snan, Ram Janmabhoomi Darshan, and Kashi Vishwanath Ganga Aarti in a single smooth circuit.", "Senior Favorite: Minimal packing &amp; short daytime drives")
        ],
        "itinerary": [
            ("Day 1 — Nagpur Arrival, Hotel Check-in &amp; Saryu Aarti", "Arrival Pickup &amp; Holy Saryu Snan", "Meet our driver at Ayodhya Station/Airport or Lucknow/Prayagraj pickup point. Settle into your pre-booked 3★ hotel near Ram Mandir and attend the mesmerizing evening Saryu Maha Aarti at Ram Ki Paidi."),
            ("Day 2 — Hanuman Garhi, Ram Lalla Darshan &amp; Temples", "Complete Ayodhya Sightseeing", "Seek blessings at Hanuman Garhi followed by priority Ram Janmabhoomi Mandir darshan. Explore Kanak Bhawan, Dashrath Mahal, Valmiki Bhawan, and Nageshwarnath Mandir in a comfortable AC Sedan/Ertiga."),
            ("Day 3 — Guptar Ghat &amp; Departure (or Kashi Extension)", "Sacred Ghats &amp; Smooth Return", "Visit Guptar Ghat &amp; Mani Parvat after sattvic breakfast. Proceed for drop-off at railway station/airport or extend seamlessly to Triveni Sangam Prayagraj and Kashi Vishwanath Varanasi.")
        ],
        "faqs": [
            ("What is the starting price of Nagpur to Ayodhya tour packages?", "Land packages starting from pickup at Ayodhya/Lucknow/Prayagraj cost ₹6,900 per person (3 days with hotel, AC cab, and local temple darshan). Including flight/train and 5-day Prayagraj + Varanasi visits, packages range from ₹12,900 to ₹22,500 per person."),
            ("Which is the best route from Nagpur to Ayodhya by train or road?", "Taking an overnight train from Nagpur Junction (NGP) to Prayagraj or Lucknow and continuing in our private AC cab is both fast and senior-friendly. Alternatively, flights via NAG to Lucknow (LKO) or Ayodhya (AYJ) save a full day."),
            ("Are vegetarian / Vidarbha-friendly meals and Marathi-speaking guides available?", "Yes, we prioritize pure sattvic vegetarian hotels/restaurants near temple corridors and provide polite local coordinators who speak Hindi, Marathi, and English fluently.")
        ]
    },
    {
        "filename": "ayodhya-varanasi-prayagraj-gaya-tour-package.html",
        "title": "Ayodhya Kashi Prayagraj Gaya Tour Package 2026 (6 Days)",
        "desc": "Book 6-Day Kashi Gaya Prayagraj Ayodhya tour package from ₹19,900: Ram Mandir VIP darshan, Sangam snan, Kashi Vishwanath &amp; Gaya Pind Daan.",
        "keywords": "kashi gaya prayagraj ayodhya tour package, kashi gaya prayag ayodhya tour package, varanasi gaya prayagraj ayodhya tour package, ayodhya prayagraj varanasi gaya tour package, kashi gaya prayag ayodhya tour package price, varanasi ayodhya prayagraj bodhgaya tour package",
        "schema_name": "Kashi Gaya Prayagraj Ayodhya Tour Package (6 Days)",
        "eyebrow": "Moksha &amp; Pind Daan Sacred 4-City Circuit",
        "h1_main": "Kashi Gaya Prayagraj Ayodhya Tour Package",
        "h1_sub": "6-Day Ram Mandir, Sangam, Kashi Vishwanath &amp; Gaya Pind Daan Yatra",
        "lead": "Complete the sacred 4-city Moksha &amp; Ramayana pilgrimage across Ayodhya, Prayagraj (Triveni Sangam), Varanasi (Kashi Vishwanath), and Gaya/Bodhgaya (Vishnupad Temple &amp; Pind Daan) with verified 3★ hotels, AC cabs, and Teerth Purohit support.",
        "direct_answer": "The 6-Day / 5-Night Kashi Gaya Prayagraj Ayodhya Tour Package starts from ₹19,900 per person (minimum 2 travelers). It covers Shri Ram Mandir darshan in Ayodhya, Triveni Sangam boat snan in Prayagraj, Kashi Vishwanath &amp; Ganga Aarti in Varanasi, and Vishnupad Temple Pind Daan / Bodhgaya darshan in Bihar via private AC SUV/Sedan.",
        "price_min": "19900",
        "review_count": "162",
        "tier1_label": "Economy Comfort Yatra",
        "tier1_name": "Budget 4-City Package",
        "tier1_price": "₹19,900",
        "tier1_desc": "5 Nights clean AC hotel stays, private AC Sedan (Dzire), Triveni boat ride &amp; temple darshan transfers.",
        "tier2_label": "Family Favorite SUV",
        "tier2_name": "Standard 6-Day Circuit",
        "tier2_price": "₹24,500",
        "tier2_desc": "Most popular! 3★ hotels with breakfast &amp; dinner, private AC Ertiga SUV, Gaya Pind Daan pandit coordination &amp; VIP entry help.",
        "tier3_label": "Luxury Senior Citizen Tier",
        "tier3_name": "Premium Innova Crysta",
        "tier3_price": "₹32,900",
        "tier3_desc": "4★ heritage/boutique hotels near temples, plush Innova Crysta, wheelchair care, boat reserve &amp; all sattvic meals.",
        "transit_heading": "Why Combine Ayodhya, Prayagraj, Kashi &amp; Gaya in One Yatra?",
        "transit_intro": "In Sanatan Dharma, visiting Triveni Sangam, Kashi Vishwanath, Gaya Dham (Vishnupad Pind Daan), alongside Ram Janmabhoomi Ayodhya fulfills both Pitru Tarpan and Teerth Darshan on one seamless highway corridor:",
        "cards": [
            ("🛕 Ayodhya Dham (Days 1–2)", "Begin at the sacred birthplace of Lord Shri Ram: holy dip at Saryu Ghat, grand Saryu Aarti, Hanuman Garhi, Shri Ram Janmabhoomi Mandir, Kanak Bhawan, and Guptar Ghat.", "Drive to Prayagraj: 165 km (~3.5 hrs via NH 330)"),
            ("🌊 Prayagraj Sangam &amp; Kashi (Days 3–4)", "Perform holy Sangam Snan by reserved boat at the confluence of Ganga, Yamuna &amp; Saraswati, visit Bade Hanuman Ji, then drive 120 km to Kashi for Vishwanath Darshan, Annapurna Devi, Sarnath &amp; Dashashwamedh Ganga Aarti.", "Drive to Gaya: 250 km (~4.5 hrs via NH 19)"),
            ("🪷 Gaya Pind Daan &amp; Bodhgaya (Days 5–6)", "Dedicated morning rituals at Vishnupad Temple &amp; Falgu River with trusted Teerth Purohit (Pandit Ji) for Pind Daan / Shradh Puja, followed by Mahabodhi Temple Bodhgaya visit and Airport/Railway drop at Gaya or Varanasi.", "Flexible Drop: Gaya (GAY), Patna (PAT) or Varanasi (VNS)")
        ],
        "itinerary": [
            ("Day 1 — Arrival in Ayodhya Dham &amp; Saryu Maha Aarti", "Ayodhya Arrival &amp; Evening Ghat", "Pickup from Ayodhya Airport (AYJ) / Ayodhya Dham Station / Lucknow. Hotel check-in. Evening holy visit to Ram Ki Paidi &amp; Saryu Maha Aarti."),
            ("Day 2 — Ram Mandir VIP Darshan &amp; Drive to Prayagraj", "Ayodhya Temples ➔ Tirtharaj Prayagraj", "Early Hanuman Garhi, Shri Ram Janmabhoomi Mandir, and Kanak Bhawan darshan. Post lunch, drive 3.5 hrs via NH330 to Prayagraj for overnight stay."),
            ("Day 3 — Triveni Sangam Snan &amp; Drive to Kashi (Varanasi)", "Sangam Boat Puja ➔ Kashi Ganga Aarti", "Morning reserved boat ride to Triveni Sangam, Bade Hanuman Ji &amp; Akshayavat. Afternoon 2.5 hr drive to Varanasi; attend evening Dashashwamedh Ghat Ganga Aarti."),
            ("Day 4 — Kashi Vishwanath Darshan &amp; Sarnath Sightseeing", "Holy Kashi Temples &amp; Morning Boat", "Dawn Subah-e-Banaras boat ride across 84 ghats, Kashi Vishwanath Corridor darshan, Kal Bhairav, Sankat Mochan, and Sarnath excursion."),
            ("Day 5 — Varanasi to Gaya Vishnupad Temple &amp; Bodhgaya", "Gaya Ji Excursion via NH19", "Morning 4.5-hour drive to Gaya Ji along NH19. Afternoon visit to Mangla Gauri Shakti Peeth and Bodhgaya Mahabodhi Temple. Overnight stay in Bodhgaya/Gaya."),
            ("Day 6 — Gaya Pind Daan / Vishnupad Puja &amp; Departure", "Morning Pitru Puja &amp; Drop", "Early morning Pind Daan, Tarpan, and Vishnupad Temple darshan coordinated with verified Teerth Purohit. Afternoon drop at Gaya Airport/Junction or return drop to Varanasi Airport (VNS).")
        ],
        "faqs": [
            ("What is the Kashi Gaya Prayagraj Ayodhya tour package price?", "The 6-Day / 5-Night complete private circuit starts from ₹19,900 per person for AC Sedan budget stays, ₹24,500 per person for 3★ hotels + AC Ertiga SUV, and ₹32,900 per person for 4★ stays with Innova Crysta."),
            ("Does the package help arrange a Teerth Purohit for Pind Daan in Gaya?", "Yes! We connect families cleanly with verified, transparent Gaya Teerth Purohits who guide Vedic Pind Daan, Asthi Visarjan, and Tarpan rituals at Vishnupad Temple &amp; Falgu River without hidden fees."),
            ("Which airport/station should we book for arrival and return?", "The cleanest zero-backtrack route is: Fly IN to Ayodhya (AYJ) or Lucknow (LKO), travel Ayodhya ➔ Prayagraj ➔ Varanasi ➔ Gaya, and fly OUT from Gaya Airport (GAY), Patna (PAT), or return to Varanasi Airport (VNS)."),
            ("Is this 4-city yatra comfortable for senior citizens?", "Absolutely. Highways between Ayodhya, Prayagraj, Kashi, and Gaya are wide 4-lane expressways, and we arrange wheelchair support at Ram Mandir, easy ghat access, and elevator-equipped hotels.")
        ]
    }
]

def build_html(p):
    fn = p["filename"]
    url = f"https://www.ayodhyadharshan.com/{fn}"
    
    # Validate lengths safely
    title_plain = htmllib.unescape(p["title"])
    desc_plain = htmllib.unescape(p["desc"])
    assert len(title_plain) <= 60, f"Title too long ({len(title_plain)}) in {fn}: {title_plain}"
    assert 115 <= len(desc_plain) <= 156, f"Desc out of range ({len(desc_plain)}) in {fn}: {desc_plain}"

    # Build JSON-LD schemas
    webpage_schema = json.dumps({
        "@context": "https://schema.org",
        "@type": "WebPage",
        "name": p["schema_name"],
        "description": desc_plain,
        "url": url
    }, indent=2, ensure_ascii=False)

    faq_schema = json.dumps({
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": htmllib.unescape(q),
                "acceptedAnswer": {"@type": "Answer", "text": htmllib.unescape(a)}
            } for q, a in p["faqs"]
        ]
    }, indent=2, ensure_ascii=False)

    agency_schema = json.dumps({
        "@context": "https://schema.org",
        "@type": "TravelAgency",
        "name": f"Ayodhya Dharshan - {p['schema_name']}",
        "url": url,
        "telephone": "+91 92352 22399",
        "image": "https://www.ayodhyadharshan.com/assets/destinations/ram-mandir.webp",
        "priceRange": "₹1,499 - ₹32,900",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Near RTO Office, Ayodhya Bypass Road",
            "addressLocality": "Ayodhya",
            "addressRegion": "Uttar Pradesh",
            "postalCode": "224123",
            "addressCountry": "IN"
        },
        "aggregateRating": {
            "@type": "AggregateRating",
            "ratingValue": "4.9",
            "reviewCount": p["review_count"]
        },
        "makesOffer": {
            "@type": "Offer",
            "name": p["schema_name"],
            "description": desc_plain,
            "price": p["price_min"],
            "priceCurrency": "INR",
            "priceValidUntil": "2027-12-31",
            "availability": "https://schema.org/InStock",
            "url": url
        }
    }, indent=2, ensure_ascii=False)

    trip_schema = json.dumps({
        "@context": "https://schema.org",
        "@type": "TouristTrip",
        "name": p["schema_name"],
        "description": desc_plain,
        "itinerary": {
            "@type": "ItemList",
            "numberOfItems": len(p["itinerary"]),
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": idx + 1,
                    "name": f"{htmllib.unescape(t_time)}: {htmllib.unescape(t_h3)}"
                } for idx, (t_time, t_h3, _) in enumerate(p["itinerary"])
            ]
        },
        "touristType": "Pilgrimage"
    }, indent=2, ensure_ascii=False)

    bc_schema = json.dumps({
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.ayodhyadharshan.com/"},
            {"@type": "ListItem", "position": 2, "name": "Destinations", "item": "https://www.ayodhyadharshan.com/destinations.html"},
            {"@type": "ListItem", "position": 3, "name": p["schema_name"], "item": url}
        ]
    }, indent=2, ensure_ascii=False)

    # Itinerary HTML
    itinerary_html = "\n".join([
        f"""          <div class="timeline-item reveal">
            <div class="timeline-time">{t_time}</div>
            <h3>{t_h3}</h3>
            <p>{t_p}</p>
          </div>""" for t_time, t_h3, t_p in p["itinerary"]
    ])

    # Cards HTML
    cards_html = "\n".join([
        f"""      <div style="background:#fff; border:1px solid #fed7aa; border-radius:12px; padding:24px; box-shadow:0 4px 12px rgba(0,0,0,0.03);">
        <h3 style="color:var(--maroon); font-size:1.25rem; margin-top:0; display:flex; align-items:center; gap:8px;">{c_h3}</h3>
        <p style="font-size:0.95rem; color:#444; line-height:1.6;">{c_p}</p>
        <div style="background:#fff7ed; padding:10px; border-radius:6px; font-size:0.88rem; color:#9a3412;"><strong>{c_note}</strong></div>
      </div>""" for c_h3, c_p, c_note in p["cards"]
    ])

    # FAQs HTML
    faqs_html = "\n".join([
        f"""      <details style="background:#fff; border:1px solid #fed7aa; border-radius:8px; padding:16px;" {"open" if idx == 0 else ""}>
        <summary style="font-weight:700; color:#78350f; cursor:pointer;">{q}</summary>
        <div style="margin-top:10px; color:#444; font-size:0.95rem; line-height:1.6;">{a}</div>
      </details>""" for idx, (q, a) in enumerate(p["faqs"])
    ])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<link rel="shortcut icon" href="favicon.ico" type="image/x-icon">
<link rel="icon" href="favicon.png" type="image/png" sizes="192x192">
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="google-adsense-account" content="ca-pub-7513283731802791">
<title>{p['title']}</title>
<meta name="description" content="{p['desc']}">
<meta name="keywords" content="{p['keywords']}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Ayodhya Dharshan">
<meta property="og:title" content="{p['title']}">
<meta property="og:description" content="{p['desc']}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://www.ayodhyadharshan.com/assets/reviews/ayodhya-night.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Marcellus&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500;1,600&family=Mukta:wght@300;400;500;600;700&display=optional" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">

<!-- WebPage Schema -->
<script type="application/ld+json">
{webpage_schema}
</script>

<!-- FAQ Schema -->
<script type="application/ld+json">
{faq_schema}
</script>

<!-- TravelAgency & Offer Schema -->
<script type="application/ld+json">
{agency_schema}
</script>

<!-- TouristTrip Schema -->
<script type="application/ld+json">
{trip_schema}
</script>

<!-- Breadcrumb Schema -->
<script type="application/ld+json">
{bc_schema}
</script>

<style>
.timeline {{
  position: relative;
  max-width: 800px;
  margin: 40px auto 0;
  padding-left: 30px;
}}
.timeline::before {{
  content: "";
  position: absolute;
  left: 8px;
  top: 10px;
  bottom: 10px;
  width: 2px;
  background: var(--gold-soft);
}}
.timeline-item {{
  position: relative;
  margin-bottom: 30px;
}}
.timeline-item::before {{
  content: "";
  position: absolute;
  left: -28px;
  top: 6px;
  width: 14px;
  height: 14px;
  border-radius: 50%;
  background: var(--saffron);
  border: 3px solid var(--bg);
  box-shadow: 0 0 0 3px var(--gold-soft);
}}
.timeline-time {{
  font-family: var(--font-display);
  font-size: 0.95rem;
  color: var(--saffron-deep);
  font-weight: 600;
  margin-bottom: 4px;
}}
.timeline-item h3 {{
  color: var(--maroon);
  font-size: 1.25rem;
  margin-bottom: 6px;
}}
.timeline-item p {{
  margin: 0;
  color: var(--ink-2);
  font-size: 0.98rem;
}}
.split-layout {{
  display: grid;
  grid-template-columns: 1.2fr 1fr;
  gap: clamp(24px, 4vw, 64px);
  align-items: start;
}}
@media (max-width: 992px) {{
  .split-layout {{
    grid-template-columns: 1fr;
  }}
}}
</style>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-7513283731802791" crossorigin="anonymous"></script>
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@ayodhyadharshan">
<meta name="twitter:title" content="{p['title']}">
<meta name="twitter:description" content="{p['desc']}">
<meta name="twitter:image" content="https://www.ayodhyadharshan.com/assets/reviews/ayodhya-night.jpg">
</head>
<body>
<nav class="site-nav">
  <div class="nav-inner">
    <a class="brand" href="index.html" aria-label="Ayodhya Dharshan home">
      <img width="500" height="500" src="assets/logo.webp" alt="Ayodhya Dharshan Logo" class="brand-mark" fetchpriority="high">
      <span class="brand-name">Ayodhya Dharshan<small>Teerth Yatra</small></span>
    </a>
    <div class="nav-links" id="navLinks">
      <a href="index.html">Home</a>
      <a href="destinations.html">Destinations</a>
      <a href="services.html">Services</a>
      <a href="yatra-cost-calculator.html">Calculator</a>
      <a href="about.html">About</a>
      <a href="blog.html">Blog</a>
      <a href="contact.html">Contact</a>
    </div>
    <div class="nav-cta">
      <a href="contact.html" class="btn btn-primary" aria-label="Plan Your Yatra"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M12 2C7 9 7 13 12 22 17 13 17 9 12 2Z"/></svg><span class="btn-text">Plan Your Yatra</span></a>
      <button class="nav-toggle" id="navToggle" aria-label="Menu">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 6h18M3 12h18M3 18h18"/></svg>
      </button>
    </div>
  </div>
</nav>

<header class="section section--tight center" style="background:var(--bg-panel); border-bottom:1px solid var(--line-soft);">
  <div class="container" style="max-width:860px;">
    <span class="eyebrow center">{p['eyebrow']}</span>
    <h1 class="display" style="font-size:clamp(2.1rem,4.3vw,3.5rem); line-height:1.2; max-width:950px; margin:0 auto 12px;">
      {p['h1_main']}
      <span style="display:block; font-size:clamp(1.25rem,2.4vw,1.8rem); color:var(--saffron-deep); font-weight:600; margin-top:8px; line-height:1.3;">{p['h1_sub']}</span>
    </h1>
    <p class="lead">{p['lead']}</p>
    <!-- AEO Direct Answer Inverted Pyramid Box -->
    <div style="background:var(--cream); border-left:4px solid var(--saffron-deep); padding:16px 22px; border-radius:0 8px 8px 0; margin:20px auto 24px; text-align:left; max-width:780px;">
      <p style="margin:0; font-size:0.98rem; line-height:1.7; color:var(--ink-1);">
        <strong>Direct Answer:</strong> {p['direct_answer']}
      </p>
    </div>
    <div style="display:flex; gap:12px; justify-content:center; flex-wrap:wrap;">
      <a href="#quote" class="btn btn-primary">Book This Package</a>
      <a href="#itinerary" class="btn btn-ghost">View Day-Wise Itinerary</a>
    </div>
  </div>
</header>

<section class="section">
  <div class="container">
    <div class="split-layout">
      <div>
        <h2 style="color:var(--maroon); margin-bottom:16px;">Complete Day-by-Day Yatra Itinerary</h2>
        <p class="muted">Custom-paced for senior citizens, families, and devotees looking for peaceful temple darshan without rush.</p>
        <div class="timeline" id="itinerary">
{itinerary_html}
        </div>
      </div>

      <div style="background:var(--cream); border:1px solid var(--line); border-radius:var(--r-lg); padding:30px; position:sticky; top:100px; box-shadow:var(--shadow-md);" id="quote">
        <h3 style="color:var(--maroon); margin-bottom:12px; font-family:var(--font-display);">Get Instant Quote &amp; Availability</h3>
        <p class="muted" style="font-size:0.95rem;">Our Ayodhya yatra coordinators call/WhatsApp you within 15 minutes with customized dates &amp; best cab/hotel rates.</p>
        <form action="thankyou.html" method="GET" style="display:grid; gap:14px;">
          <input type="hidden" name="city" value="{p['schema_name']}">
          <div>
            <label style="display:block; font-weight:600; margin-bottom:4px; font-size:0.9rem;">Your Name</label>
            <input type="text" name="name" required placeholder="Enter full name" style="width:100%; padding:10px; border-radius:var(--r-sm); border:1px solid var(--line); font-family:inherit;">
          </div>
          <div>
            <label style="display:block; font-weight:600; margin-bottom:4px; font-size:0.9rem;">Phone Number (WhatsApp)</label>
            <input type="tel" name="phone" required placeholder="+91 XXXXX XXXXX" style="width:100%; padding:10px; border-radius:var(--r-sm); border:1px solid var(--line); font-family:inherit;">
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px;">
            <div>
              <label style="display:block; font-weight:600; margin-bottom:4px; font-size:0.9rem;">Yatris count</label>
              <input type="number" name="people" min="1" required value="2" style="width:100%; padding:10px; border-radius:var(--r-sm); border:1px solid var(--line); font-family:inherit;">
            </div>
            <div>
              <label style="display:block; font-weight:600; margin-bottom:4px; font-size:0.9rem;">Travel Dates</label>
              <input type="text" name="dates" placeholder="e.g. 20 Dec 2026" required style="width:100%; padding:10px; border-radius:var(--r-sm); border:1px solid var(--line); font-family:inherit;">
            </div>
          </div>
          <button type="submit" class="btn btn-primary" style="justify-content:center; width:100%; margin-top:8px;">Check Rates &amp; Book</button>
          <a href="https://wa.me/919235222399?text=Jai%20Shree%20Ram!%20I%20want%20details%20for%20{htmllib.escape(p['schema_name']).replace(' ', '%20')}." target="_blank" rel="noopener" class="btn btn-ghost" style="width:100%; justify-content:center; border-color:var(--saffron);">💬 WhatsApp: +91 92352 22399</a>
        </form>
      </div>
    </div>
  </div>
</section>

<!-- Transparent Package Fares + AEO Comparison Table -->
<section class="section" style="background:var(--cream); border-top:1px solid var(--line-soft);">
  <div class="container">
    <h2 class="center" style="color:var(--maroon); margin-bottom:36px;">Verified 2026–2027 Package Fares &amp; Tiers</h2>
    <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(280px, 1fr)); gap:24px; margin-bottom:40px;">
      <div style="background:#FEFCF7; border:1px solid var(--line); border-radius:var(--r-md); padding:24px; display:flex; flex-direction:column; justify-content:space-between;">
        <div>
          <span style="color:var(--saffron); font-weight:600; font-size:0.85rem; text-transform:uppercase;">{p['tier1_label']}</span>
          <h3 style="margin:5px 0 15px; color:var(--maroon);">{p['tier1_name']}</h3>
          <p class="muted" style="font-size:0.95rem;">{p['tier1_desc']}</p>
          <div style="font-size:1.8rem; font-weight:700; color:var(--ink); margin:15px 0;">{p['tier1_price']} <small style="font-size:0.9rem; font-weight:400; color:var(--ink-3);">/ person</small></div>
        </div>
        <a href="#quote" class="btn btn-ghost" style="width:100%; justify-content:center;">Inquire Now</a>
      </div>

      <div style="background:#FEFCF7; border:2px solid var(--saffron); border-radius:var(--r-md); padding:24px; display:flex; flex-direction:column; justify-content:space-between; box-shadow:var(--shadow-md); position:relative;">
        <span style="position:absolute; top:-12px; left:50%; transform:translateX(-50%); background:var(--saffron); color:white; padding:3px 12px; border-radius:99px; font-size:0.75rem; font-weight:600; text-transform:uppercase;">Most Popular</span>
        <div>
          <span style="color:var(--saffron); font-weight:600; font-size:0.85rem; text-transform:uppercase;">{p['tier2_label']}</span>
          <h3 style="margin:5px 0 15px; color:var(--maroon);">{p['tier2_name']}</h3>
          <p class="muted" style="font-size:0.95rem;">{p['tier2_desc']}</p>
          <div style="font-size:1.8rem; font-weight:700; color:var(--ink); margin:15px 0;">{p['tier2_price']} <small style="font-size:0.9rem; font-weight:400; color:var(--ink-3);">/ person</small></div>
        </div>
        <a href="#quote" class="btn btn-primary" style="width:100%; justify-content:center;">Inquire Now</a>
      </div>

      <div style="background:#FEFCF7; border:1px solid var(--line); border-radius:var(--r-md); padding:24px; display:flex; flex-direction:column; justify-content:space-between;">
        <div>
          <span style="color:var(--saffron); font-weight:600; font-size:0.85rem; text-transform:uppercase;">{p['tier3_label']}</span>
          <h3 style="margin:5px 0 15px; color:var(--maroon);">{p['tier3_name']}</h3>
          <p class="muted" style="font-size:0.95rem;">{p['tier3_desc']}</p>
          <div style="font-size:1.8rem; font-weight:700; color:var(--ink); margin:15px 0;">{p['tier3_price']} <small style="font-size:0.9rem; font-weight:400; color:var(--ink-3);">/ person</small></div>
        </div>
        <a href="#quote" class="btn btn-ghost" style="width:100%; justify-content:center;">Inquire Now</a>
      </div>
    </div>

    <div style="overflow-x:auto; background:#fff; border:1px solid var(--line); border-radius:10px; padding:16px;">
      <table style="width:100%; border-collapse:collapse; text-align:left; font-size:0.92rem;">
        <thead>
          <tr style="background:var(--cream); color:var(--maroon); border-bottom:2px solid var(--saffron);">
            <th style="padding:10px 14px;">Package Tier</th>
            <th style="padding:10px 14px;">Starting Fare</th>
            <th style="padding:10px 14px;">Hotels &amp; Vehicle</th>
            <th style="padding:10px 14px;">Darshan Support</th>
          </tr>
        </thead>
        <tbody>
          <tr style="border-bottom:1px solid var(--line-soft);">
            <td style="padding:10px 14px;"><strong>{p['tier1_name']}</strong></td>
            <td style="padding:10px 14px; font-weight:700; color:var(--saffron-deep);">{p['tier1_price']} / person</td>
            <td style="padding:10px 14px;">Clean Budget Hotel + Private AC Sedan</td>
            <td style="padding:10px 14px;">Darshan slot &amp; locker coordination</td>
          </tr>
          <tr style="border-bottom:1px solid var(--line-soft); background:#FFFDF8;">
            <td style="padding:10px 14px;"><strong>{p['tier2_name']}</strong></td>
            <td style="padding:10px 14px; font-weight:700; color:var(--saffron-deep);">{p['tier2_price']} / person</td>
            <td style="padding:10px 14px;">Verified 3★ AC Hotel + Ertiga/Dzire</td>
            <td style="padding:10px 14px;">Priority Sugam Darshan &amp; Aarti assistance</td>
          </tr>
          <tr>
            <td style="padding:10px 14px;"><strong>{p['tier3_name']}</strong></td>
            <td style="padding:10px 14px; font-weight:700; color:var(--saffron-deep);">{p['tier3_price']} / person</td>
            <td style="padding:10px 14px;">4★ Luxury Hotel + Innova Crysta</td>
            <td style="padding:10px 14px;">Wheelchair, VIP escort &amp; Flight support</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</section>

<!-- Transit & Regional Guide -->
<section class="section" style="background:#fffaf0; border-top:1px solid var(--line-soft); border-bottom:1px solid var(--line-soft); padding:60px 0;">
  <div class="container" style="max-width:1000px;">
    <h2 style="color:var(--maroon); font-size:clamp(1.7rem,3vw,2.4rem); text-align:center; margin-bottom:14px;">{p['transit_heading']}</h2>
    <p style="text-align:center; color:#555; max-width:800px; margin:0 auto 36px; font-size:1.03rem;">{p['transit_intro']}</p>
    <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(280px, 1fr)); gap:24px; margin-bottom:40px;">
{cards_html}
    </div>

    <h3 style="color:var(--maroon); font-size:1.5rem; margin-bottom:20px;">Frequently Asked Questions</h3>
    <div style="display:grid; gap:16px;">
{faqs_html}
    </div>
  </div>
</section>

<!-- ===== SACRED YATRA CIRCUITS & GUIDES FOOTER NAV ===== -->
<section class="bg-amber-950 text-amber-100 py-10 border-t border-amber-800/60" style="background:#2C0B0E; color:#fde68a; padding:40px 20px; font-family:sans-serif; font-size:14px; line-height:1.6;">
  <div style="max-width:1200px; margin:0 auto; display:grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap:24px;">
    <div>
      <h4 style="color:#fbbf24; font-weight:700; font-size:16px; margin-bottom:12px; border-bottom:1px solid #78350f; padding-bottom:6px;">Sacred Yatra Packages</h4>
      <ul style="list-style:none; padding:0; margin:0;">
        <li><a href="https://www.ayodhyadharshan.com/" style="color:#fef08a; text-decoration:none; font-weight:700;">Ayodhya Darshan Portal</a></li>
        <li><a href="ayodhya-tour-package.html" style="color:#fef08a; text-decoration:none;">Ayodhya Tour Package</a></li>
        <li><a href="ayodhya-same-day-tour.html" style="color:#fef08a; text-decoration:none;">Ayodhya Same Day Tour</a></li>
        <li><a href="ayodhya-varanasi-tour-package.html" style="color:#fef08a; text-decoration:none;">Ayodhya Varanasi Tour Package</a></li>
        <li><a href="ayodhya-prayagraj-varanasi-tour-package.html" style="color:#fef08a; text-decoration:none;">Ayodhya Kashi Prayagraj Yatra</a></li>
        <li><a href="ayodhya-varanasi-prayagraj-gaya-tour-package.html" style="color:#fef08a; text-decoration:none;">Kashi Gaya Prayagraj Ayodhya</a></li>
      </ul>
    </div>
    <div>
      <h4 style="color:#fbbf24; font-weight:700; font-size:16px; margin-bottom:12px; border-bottom:1px solid #78350f; padding-bottom:6px;">Regional Tour Packages</h4>
      <ul style="list-style:none; padding:0; margin:0;">
        <li><a href="delhi-to-ayodhya-tour-package.html" style="color:#fef08a; text-decoration:none;">Delhi to Ayodhya Package</a></li>
        <li><a href="mumbai-to-ayodhya-tour-package.html" style="color:#fef08a; text-decoration:none;">Mumbai to Ayodhya Package</a></li>
        <li><a href="pune-to-ayodhya-tour-package.html" style="color:#fef08a; text-decoration:none;">Pune to Ayodhya Package</a></li>
        <li><a href="nagpur-to-ayodhya-tour-package.html" style="color:#fef08a; text-decoration:none;">Nagpur to Ayodhya Package</a></li>
        <li><a href="bengaluru-to-ayodhya-tour-package.html" style="color:#fef08a; text-decoration:none;">Bangalore to Ayodhya Package</a></li>
        <li><a href="ahmedabad-to-ayodhya-tour-package.html" style="color:#fef08a; text-decoration:none;">Ahmedabad to Ayodhya Package</a></li>
      </ul>
    </div>
    <div>
      <h4 style="color:#fbbf24; font-weight:700; font-size:16px; margin-bottom:12px; border-bottom:1px solid #78350f; padding-bottom:6px;">Other Sacred Destinations</h4>
      <ul style="list-style:none; padding:0; margin:0;">
        <li><a href="varanasi-same-day-tour-package.html" style="color:#fef08a; text-decoration:none;">Varanasi Same Day Tour</a></li>
        <li><a href="prayagraj-tour-package.html" style="color:#fef08a; text-decoration:none;">Prayagraj Sangam Tour</a></li>
        <li><a href="chitrakoot-tour-package.html" style="color:#fef08a; text-decoration:none;">Chitrakoot Dham Package</a></li>
        <li><a href="naimisharanya-tour-package.html" style="color:#fef08a; text-decoration:none;">Naimisharanya Package</a></li>
        <li><a href="vrindavan-tour-package.html" style="color:#fef08a; text-decoration:none;">Mathura Vrindavan Package</a></li>
      </ul>
    </div>
    <div>
      <h4 style="color:#fbbf24; font-weight:700; font-size:16px; margin-bottom:12px; border-bottom:1px solid #78350f; padding-bottom:6px;">Yatra Travel Guides</h4>
      <ul style="list-style:none; padding:0; margin:0;">
        <li><a href="blog-ram-mandir-vip-pass-booking-guide.html" style="color:#fef08a; text-decoration:none;">Ram Mandir VIP Pass Guide</a></li>
        <li><a href="blog-saryu-ghat-aarti-timings-ayodhya-guide.html" style="color:#fef08a; text-decoration:none;">Saryu Aarti Timings Guide</a></li>
        <li><a href="blog-kashi-vishwanath-sugam-darshan-guide.html" style="color:#fef08a; text-decoration:none;">Kashi Sugam Darshan Guide</a></li>
        <li><a href="yatra-cost-calculator.html" style="color:#fef08a; text-decoration:none;">Yatra Cost Calculator</a></li>
        <li><a href="terms.html" style="color:#fef08a; text-decoration:none;">Terms &amp; Cancellation Policy</a></li>
      </ul>
    </div>
  </div>
</section>

<footer class="site-foot">
  <div class="container foot-grid">
    <div class="foot-brand">
      <div class="brand" style="margin-bottom:16px;">
        <img width="500" height="500" src="assets/logo.webp" alt="Ayodhya Dharshan Logo" class="brand-mark" fetchpriority="high">
        <span class="brand-name" style="color:#FCEFD9;">Ayodhya Dharshan<small>Teerth Yatra</small></span>
      </div>
      <p>Soulful, fully-managed pilgrimages across the holiest cities of Uttar Pradesh — guided with reverence and care.</p>
    </div>
    <div><h4>Explore</h4>
      <a href="destinations.html">Destinations</a>
      <a href="services.html">Services</a>
      <a href="yatra-cost-calculator.html">Calculator</a>
      <a href="about.html">About Us</a>
      <a href="blog.html">Blog</a>
      <a href="contact.html">Contact</a>
    </div>
    <div><h4>Cities</h4>
      <a href="destinations.html#ayodhya">Ayodhya</a>
      <a href="destinations.html#varanasi">Varanasi</a>
      <a href="destinations.html#prayagraj">Prayagraj</a>
      <a href="destinations.html#chitrakoot">Chitrakoot</a>
    </div>
    <div><h4>Reach Us</h4>
      <a href="tel:+919235222399">+91 92352 22399</a>
      <a href="mailto:yatra@ayodhyadharshan.com">yatra@ayodhyadharshan.com</a>
      <a href="contact.html">RTO Office, Ayodhya</a>
      <a href="https://share.google/Q6wXLDvNd2VDOzNUp" target="_blank" rel="noopener">Find us on Google Maps</a>
      <a href="https://wa.me/919235222399?text=Jai%20Shree%20Ram!%20I%20want%20to%20enquire%20about%20Ayodhya%20Dharshan%20tour%20packages." target="_blank" rel="noopener">WhatsApp · 24×7</a>
    </div>
  </div>
  <div class="container foot-bottom">
    <span>© 2026 Ayodhya Dharshan · Teerth Yatra Seva</span>
    <span>॥ श्री राम जय राम जय जय राम ॥</span>
  </div>
</footer>

<script>
const navToggle=document.getElementById('navToggle'), navLinks=document.getElementById('navLinks');
navToggle&&navToggle.addEventListener('click',()=>navLinks.classList.toggle('open'));
const io=new IntersectionObserver((es)=>es.forEach(e=>{{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target);}}}}),{{threshold:.1}});
document.querySelectorAll('.reveal').forEach(el=>io.observe(el));
</script>

<div class="mobile-sticky-cta">
  <a href="tel:+919235222399" class="cta-call">
    <svg viewBox="0 0 24 24" style="width: 20px; height: 20px;"><path d="M6.62,10.79C8.06,13.62 10.38,15.94 13.21,17.38L15.41,15.18C15.69,14.9 16.08,14.82 16.43,14.93C17.55,15.3 18.75,15.5 20,15.5A1,1 0 0,1 21,16.5V20A1,1 0 0,1 20,21A17,17 0 0,1 3,4A1,1 0 0,1 4,3H7.5A1,1 0 0,1 8.5,4C8.7,5.25 8.9,6.45 9.27,7.57C9.38,7.92 9.3,8.31 9.03,8.59L6.62,10.79Z"/></svg>
    <span>Call Now</span>
  </a>
  <a href="https://wa.me/919235222399?text=Jai%20Shree%20Ram!%20I%20want%20to%20enquire%20about%20Ayodhya%20Dharshan%20tour%20packages." class="cta-whatsapp" target="_blank" rel="noopener noreferrer">
    <svg viewBox="0 0 24 24" style="width: 20px; height: 20px;"><path d="M12.04 2c-5.46 0-9.91 4.45-9.91 9.91 0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38c1.45.79 3.08 1.21 4.74 1.21 5.46 0 9.91-4.45 9.91-9.91 0-2.65-1.03-5.14-2.9-7.01A9.816 9.816 0 0 0 12.04 2zm5.83 14.12c-.24.68-1.22 1.25-1.7 1.29-.48.04-.97.19-3.07-.63-2.67-1.05-4.4-3.76-4.53-3.94-.13-.18-1.07-1.42-1.07-2.72 0-1.29.67-1.93.91-2.19.24-.26.54-.33.72-.33.18 0 .36.01.52.02.17.01.39-.06.61.47.24.58.82 2.01.89 2.16.07.15.12.33.02.52-.1.19-.21.31-.36.48-.15.17-.32.39-.46.52-.16.15-.33.31-.14.63.19.32.85 1.4 1.82 2.26.97.86 1.79 1.13 2.11 1.26.32.13.51.1.7-.12.19-.22.82-.96 1.04-1.29.22-.33.45-.28.76-.16.31.12 1.99.94 2.33 1.11.34.17.57.26.65.41.08.15.08.88-.16 1.56z"/></svg>
    <span>WhatsApp Chat</span>
  </a>
</div>

<script src="conversion-tracker.js" defer></script>

<a href="https://wa.me/919235222399?text=Jai%20Shree%20Ram!%20I%20want%20to%20enquire%20about%20Ayodhya%20Dharshan%20tour%20packages." class="whatsapp-float" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">
  <svg viewBox="0 0 24 24"><path d="M12.04 2c-5.46 0-9.91 4.45-9.91 9.91 0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38c1.45.79 3.08 1.21 4.74 1.21 5.46 0 9.91-4.45 9.91-9.91 0-2.65-1.03-5.14-2.9-7.01A9.816 9.816 0 0 0 12.04 2zm5.83 14.12c-.24.68-1.22 1.25-1.7 1.29-.48.04-.97.19-3.07-.63-2.67-1.05-4.4-3.76-4.53-3.94-.13-.18-1.07-1.42-1.07-2.72 0-1.29.67-1.93.91-2.19.24-.26.54-.33.72-.33.18 0 .36.01.52.02.17.01.39-.06.61.47.24.58.82 2.01.89 2.16.07.15.12.33.02.52-.1.19-.21.31-.36.48-.15.17-.32.39-.46.52-.16.15-.33.31-.14.63.19.32.85 1.4 1.82 2.26.97.86 1.79 1.13 2.11 1.26.32.13.51.1.7-.12.19-.22.82-.96 1.04-1.29.22-.33.45-.28.76-.16.31.12 1.99.94 2.33 1.11.34.17.57.26.65.41.08.15.08.88-.16 1.56z"/></svg>
</a>

</body>
</html>
"""

def main():
    for p in PAGES:
        out_path = os.path.join(ROOT_DIR, p["filename"])
        content = build_html(p)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"✅ Created high-intent search term landing page: {p['filename']}")

if __name__ == "__main__":
    main()
