import os
import re
import html as htmllib

ROOT_DIR = "/Users/rishabhjaiswal/ayodhya-darshan"

# Explicit, handcrafted titles (<= 60 chars) & meta descriptions (120-155 chars)
OVERRIDES = {
    "about.html": (
        "About Ayodhya Dharshan | Trusted Pilgrimage Tour Operator",
        "Trusted Ayodhya, Varanasi & Prayagraj pilgrimage tour operator since 2009. 12,000+ devotees served, verified AC cabs, 3★ hotels & 24×7 support."
    ),
    "ahmedabad-to-ayodhya-tour-package.html": (
        "Ahmedabad to Ayodhya Tour Package: Flights & VIP Darshan",
        "Book Ahmedabad to Ayodhya tour packages from Gujarat with flight/train help, hotel stays near Ram Mandir, private AC cabs & VIP darshan passes."
    ),
    "ayodhya-prayagraj-tour-package.html": (
        "Ayodhya Prayagraj Tour Package: Ram Mandir & Sangam",
        "Book 3-Day Ayodhya Prayagraj tour package from ₹11,500. Covers Ram Janmabhoomi VIP darshan, Triveni Sangam boat snan, 3★ hotels & AC cab."
    ),
    "ayodhya-prayagraj-varanasi-tour-package.html": (
        "Ayodhya Prayagraj Varanasi Tour Package: 5-Day Yatra",
        "Book 5-Day Kashi, Prayagraj & Ayodhya tour from ₹17,500. Includes Ram Mandir VIP entry, Triveni Sangam snan, Ganga Aarti, hotels & AC cabs."
    ),
    "bengaluru-to-ayodhya-tour-package.html": (
        "Bengaluru to Ayodhya Tour Package: Flights & VIP Darshan",
        "Book Bengaluru to Ayodhya tour packages with direct flight assistance, Ram Mandir VIP darshan passes, nearby hotels & private AC cab transfers."
    ),
    "blog-ayodhya-14-kosi-parikrama-traffic-advisory-parking-routes.html": (
        "Ayodhya 14 Kosi & 5 Kosi Parikrama: Traffic & Parking",
        "Ayodhya 14 Kosi & 5 Kosi Parikrama traffic advisory: NH-27 diversions, zero-vehicle entry dates, 16 satellite parking lots, EV shuttles & drop points."
    ),
    "blog-ayodhya-airport-to-ram-mandir-distance-taxi-fare.html": (
        "Ayodhya Airport to Ram Mandir Distance & Cab Fare (2026)",
        "Ayodhya Airport (AYJ) to Ram Mandir distance is 8.5–10 km (20 mins). Check verified 2026 taxi fares, EV shuttle bus routes & AC cab booking."
    ),
    "blog-ayodhya-deepotsav-drone-laser-show-timings-viewing-spots.html": (
        "Ayodhya Deepotsav Drone & Laser Show: Timings & Spots",
        "Ayodhya Deepotsav mega drone & laser show guide: Ram Ki Paidi evening timings, best free viewing ghats, pass rules & parking routes."
    ),
    "blog-ayodhya-deepotsav-traffic-advisory-parking-routes.html": (
        "Ayodhya Deepotsav Traffic Advisory: Parking & Cab Routes",
        "Ayodhya Deepotsav traffic advisory: NH-27 highway diversions, Saket & Tedhi Bazar zero-vehicle zones, satellite parking lots & EV shuttle drops."
    ),
    "blog-ayodhya-kashi-mathura-7-day-tour-package-itinerary.html": (
        "Ayodhya Kashi Mathura 7-Day Tour Package Itinerary",
        "Complete 7-Day Ayodhya, Kashi & Mathura Vrindavan tour itinerary & 2026 prices. Book luxury AC cabs, VIP darshan assistance & sattvic hotels."
    ),
    "blog-ayodhya-kashi-vip-darshan-complete-guide.html": (
        "Ayodhya & Kashi VIP Darshan 2026: Free Slots & Timings",
        "Complete 2026 guide for Ram Mandir & Kashi Vishwanath Sugam VIP darshan: free official online slots, gate numbers, Aarti timings & senior tips."
    ),
    "blog-ayodhya-new-year-2027-tour-package-ram-mandir-darshan-guide.html": (
        "Ayodhya New Year Tour Package 2027: Ram Mandir Darshan",
        "Book Ayodhya New Year 2027 tour from ₹5,499: 31st Dec & 1st Jan Ram Mandir darshan, Saryu Aarti, 3★/4★ heated hotels & cabs. Call +91 92352 22399."
    ),
    "blog-ayodhya-ram-mandir-locker-facility-mobile-deposit-rules.html": (
        "Ayodhya Ram Mandir Locker Facility & Mobile Rules (2026)",
        "Can you carry phones inside Ayodhya Ram Mandir? Check free locker rules at Janmabhoomi Path, banned items, cloakroom locations & security tips."
    ),
    "blog-ayodhya-ram-mandir-offline-aarti-pass-counter-guide.html": (
        "Ayodhya Ram Mandir Offline Aarti Pass & Counter Guide",
        "Online slots full? Learn how to collect free Ram Mandir offline Aarti & Sugam passes at Ram Katha Park counters, timings & Aadhaar ID rules."
    ),
    "blog-ayodhya-ram-mandir-photography-camera-drone-rules.html": (
        "Ayodhya Ram Mandir Camera, Phone & Drone Rules (2026)",
        "Official Ram Mandir Ayodhya photography rules: mobile phone ban inside sanctum, DSLR/GoPro locker rules, drone restrictions & top photo spots."
    ),
    "blog-ayodhya-ram-mandir-senior-citizen-wheelchair-guide.html": (
        "Ayodhya Ram Mandir Senior Citizen & Wheelchair Guide",
        "Visiting Ram Mandir Ayodhya with elderly parents? Check free wheelchairs, battery golf carts, Sugam priority entry passes & gate drop access."
    ),
    "blog-ayodhya-ram-mandir-vip-darshan-timings-guide.html": (
        "Ram Mandir VIP Darshan Timings, Pass Booking & Rules",
        "Complete 2026 guide to Ram Mandir Ayodhya VIP Sugam darshan timings, free online slot booking, Hanuman Garhi, Saryu Aarti & local cab fares."
    ),
    "blog-ayodhya-same-day-tour-itinerary.html": (
        "Ayodhya Same Day Tour Plan: Ram Mandir & 1-Day Route",
        "One-day Ayodhya sightseeing itinerary covering Ram Janmabhoomi, Hanuman Garhi, Kanak Bhawan, Dashrath Mahal & evening Saryu Aarti with AC cab."
    ),
    "blog-ayodhya-to-chitrakoot-distance-taxi-fare.html": (
        "Ayodhya to Chitrakoot Distance, Route & Taxi Fare (2026)",
        "Ayodhya to Chitrakoot distance by road (~275 km), driving route, travel time & verified 2026 AC cab fares for Dzire, Ertiga & Innova Crysta."
    ),
    "blog-ayodhya-to-prayagraj-taxi-fare-cab-booking.html": (
        "Ayodhya to Prayagraj Taxi Fare: AC Cab Booking 2026",
        "Ayodhya to Prayagraj Triveni Sangam cab fares via NH330: check verified 2026 rates for Dzire, Ertiga & Innova Crysta. Instant WhatsApp booking."
    ),
    "blog-ayodhya-to-varanasi-distance-travel-guide.html": (
        "Ayodhya to Varanasi Distance: Trains, Bus & Taxi Fares",
        "Ayodhya to Varanasi (Kashi) distance is ~200 km (4 hrs). Compare Vande Bharat Express trains, road routes & 2026 private AC cab fares."
    ),
    "blog-ayodhya-to-varanasi-tour-package-price-itinerary-booking-guide.html": (
        "Ayodhya to Varanasi Tour Package: Price & Itinerary",
        "Book Ayodhya to Varanasi 2026 packages from ₹6,499/person: 3D & 4D itineraries, Ram Mandir & Kashi VIP darshan, AC cabs & 3★ hotels."
    ),
    "blog-ayodhya-tour-package-for-family-price-itinerary-guide.html": (
        "Ayodhya Family Tour Package 2026–2027: Price & Hotels",
        "Book Ayodhya family tour packages from ₹4,499/person: spacious 3★ family suites, AC Ertiga/Innova cab, VIP darshan help & sattvic meals."
    ),
    "blog-ayodhya-tour-package-for-senior-citizens-parents-guide.html": (
        "Ayodhya Tour Package for Senior Citizens (2026 Guide)",
        "Senior citizen Ayodhya tour from ₹4,999: wheelchair & golf cart coordination, Sugam VIP entry, lift-equipped hotels & AC cabs. +91 92352 22399."
    ),
    "blog-ayodhya-varanasi-prayagraj-tour-package-price-itinerary-guide.html": (
        "Ayodhya Varanasi Prayagraj Tour: 2026 Price & Plan",
        "Book 4D/5D Ayodhya, Varanasi & Prayagraj packages from ₹8,999: Triveni Sangam boat snan, Ram Mandir & Kashi VIP darshan & private AC cabs."
    ),
    "blog-ayodhya-winter-travel-guide-darshan-timings.html": (
        "Ayodhya Ram Mandir Winter Travel Guide (2026–2027)",
        "Planning winter darshan at Ayodhya Ram Mandir (Dec–Feb)? Check winter darshan timings, warm 3★ hotels, fog travel advisory & morning Aarti tips."
    ),
    "blog-chitrakoot-tour-guide.html": (
        "Chitrakoot Yatra Guide 2026: Kamadgiri & Ramghat",
        "Complete Chitrakoot Dham travel guide: Kamadgiri Parikrama, Ramghat Mandakini Aarti, Gupt Godavari caves, Hanuman Dhara & AC tour packages."
    ),
    "blog-gorakhpur-to-ayodhya-taxi-fare-cab-booking.html": (
        "Gorakhpur to Ayodhya Taxi Fare & Cab Booking 2026",
        "Gorakhpur (GOP) to Ayodhya Ram Mandir taxi fare & 2.5-hour highway route: check 2026 rates for Dzire, Ertiga & Innova Crysta airport pickups."
    ),
    "blog-kashi-vishwanath-sugam-darshan-guide.html": (
        "Kashi Vishwanath Sugam Darshan Booking Guide 2026",
        "Kashi Vishwanath Varanasi VIP Sugam Darshan guide: ₹250 ticket rules, online slot booking steps, Aarti pass timings, dress code & gate entry."
    ),
    "blog-naimisharanya-tour-guide.html": (
        "Naimisharanya Yatra Guide 2026: Chakra Tirth",
        "Naimisharanya (Neemsar) travel guide: Chakra Tirth holy snan, Maa Lalita Devi Shakti Peeth, Vyas Gaddi & 1-day AC cabs from Lucknow/Ayodhya."
    ),
    "blog-prayagraj-sangam-boat-booking-guide.html": (
        "Prayagraj Sangam Boat Booking Guide 2026: Rates",
        "Prayagraj Triveni Sangam boat booking guide: official 2026 boat rates, holy dip snan rituals, Bade Hanuman Ji timings & AC taxi transfers."
    ),
    "blog-prayagraj-to-ayodhya-taxi-fare-cab-booking.html": (
        "Prayagraj to Ayodhya Taxi Fare & Cab Booking 2026",
        "Prayagraj to Ayodhya Ram Mandir taxi fares (from ₹2,899 Dzire, ₹4,199 Ertiga): check NH330 highway travel time & book clean private AC cabs."
    ),
    "blog-saryu-ghat-aarti-timings-ayodhya-guide.html": (
        "Saryu Ghat Aarti Timings Ayodhya & VIP Entry (2026)",
        "Check Ayodhya Saryu Maha Aarti timings (6:30 PM evening): Naya Ghat & Ram Ki Paidi spots, VIP seating, boat rides & photography tips."
    ),
    "blog-sawan-yatra-vip-darshan-guide.html": (
        "Sawan Month Yatra Guide 2026: VIP Darshan Pass",
        "Avoid 4-hour queues during Sawan Mondays: book Kashi Vishwanath & Ayodhya Ram Mandir Sugam VIP darshan passes, AC cabs & family tours."
    ),
    "blog-varanasi-air-show-wings-over-ganges-namo-ghat-guide.html": (
        "Varanasi Air Show 2026: Wings Over Ganges Guide",
        "Varanasi Air Show (Wings Over Ganges) at Namo Ghat: check schedule, free viewing spots & combine your trip with an Ayodhya or Kashi tour."
    ),
    "blog-varanasi-dev-deepawali-2026-dates-boat-booking-laser-show-schedule.html": (
        "Varanasi Dev Deepawali 2026: Dates, Boats & Laser Show",
        "Varanasi Dev Deepawali 2026 dates, Ganga boat booking rates, Chet Singh Ghat laser show schedule & combined Kashi-Ayodhya tour packages."
    ),
    "blog-varanasi-to-ayodhya-taxi-fare-travel-comparison.html": (
        "Varanasi to Ayodhya Taxi Fare, Cab & Train Guide",
        "Compare Varanasi to Ayodhya taxi fares (Dzire ₹3,499, Ertiga ₹4,899, Innova Crysta) vs Vande Bharat train timings & road travel time."
    ),
    "blog-varanasi-tour-package-price-itinerary-booking-guide.html": (
        "Varanasi Tour Package 2026: Price & 3-Day Itinerary",
        "Varanasi Kashi tour packages from ₹1,799/person: 1D, 2D & 3D itineraries, Kashi Vishwanath VIP darshan, Ganga boat ride & private AC cabs."
    ),
    "blog.html": (
        "Yatra Blog — Ayodhya, Varanasi & Prayagraj Tour Guides",
        "Expert Ayodhya darshan guides, Ram Mandir timing updates, Varanasi itineraries & budget planners from Ayodhya Dharshan. Plan your UP yatra today."
    ),
    "contact.html": (
        "Contact Ayodhya Dharshan | Book Ayodhya Tour Packages",
        "Enquire & book your Ayodhya, Varanasi or Prayagraj darshan tour package. Call +91 92352 22399 for free quotes and 24×7 pilgrimage support."
    ),
    "full-ramayana-circuit-tour-package.html": (
        "Full Ramayana Circuit Tour Package: 8-Day Sacred Yatra",
        "Book our 8-Day Ramayana Circuit tour from ₹31,900: Ayodhya, Naimisharanya, Prayagraj, Chitrakoot & Varanasi with AC cabs & family hotels."
    ),
    "services.html": (
        "Ayodhya Tour Packages & Cab Booking Prices",
        "Compare Ayodhya, Varanasi & Prayagraj tour packages from ₹7,900/person with hotels, private AC cabs, VIP darshan assistance & local guides."
    ),
    "varanasi-same-day-tour-package.html": (
        "Varanasi Same Day Tour Package | Kashi Darshan",
        "Book 1-Day Varanasi Kashi Darshan tour (₹2,900/cab): Kashi Vishwanath VIP entry, Sarnath, sunrise boat ride & evening Ganga Aarti seating."
    ),
}

def update_meta(filepath, new_title, new_desc):
    with open(filepath, "r", encoding="utf-8") as f:
        html = f.read()

    t_esc = htmllib.escape(new_title)
    d_esc = htmllib.escape(new_desc)

    html = re.sub(r"<title>.*?</title>", f"<title>{t_esc}</title>", html, count=1, flags=re.S | re.I)
    html = re.sub(r'<meta\s+name="description"\s+content="[^"]*"', f'<meta name="description" content="{d_esc}"', html, count=1, flags=re.I)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(html)

def main():
    updated = 0
    for fname, (title, desc) in OVERRIDES.items():
        path = os.path.join(ROOT_DIR, fname)
        if not os.path.exists(path):
            print("Missing:", fname)
            continue
        assert len(title) <= 60, f"Title too long ({len(title)}): {fname} -> {title}"
        assert 110 <= len(desc) <= 156, f"Desc out of range ({len(desc)}): {fname} -> {desc}"
        update_meta(path, title, desc)
        updated += 1
    print(f"✅ Updated titles & meta descriptions in {updated} files.")

if __name__ == "__main__":
    main()
