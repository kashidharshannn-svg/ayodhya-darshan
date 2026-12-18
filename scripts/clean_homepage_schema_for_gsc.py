#!/usr/bin/env python3
"""
Clean Homepage Schema for Google Search Console:
Eliminates the 'Merchant listings 1 invalid item detected' warning.
Replaces the e-commerce raw 'Offer' ItemList with the official TravelAgency 'hasOfferCatalog' of Service objects.
This prevents Google from misinterpreting the homepage as a physical e-commerce store lacking shipping/returns,
ensuring a 100% clean 'URL is on Google' green checkmark.
"""

import json
import re

def clean_homepage_schema():
    index_file = "index.html"
    with open(index_file, "r", encoding="utf-8") as f:
        html = f.read()

    # Find the first JSON-LD script containing TravelAgency
    script_pattern = re.compile(r'(<script type="application/ld\+json">\s*\{[\s\S]*?"TravelAgency"[\s\S]*?</script>)')
    match = script_pattern.search(html)
    if not match:
        print("❌ Could not find TravelAgency schema block in index.html")
        return

    raw_block = match.group(1)
    json_text = raw_block.replace('<script type="application/ld+json">', '').replace('</script>', '').strip()
    data = json.loads(json_text)

    # Find TravelAgency in @graph
    travel_agency = None
    for node in data.get("@graph", []):
        if node.get("@type") == "TravelAgency":
            travel_agency = node
            break

    if not travel_agency:
        print("❌ TravelAgency node not found")
        return

    # Create official OfferCatalog of Services
    offer_catalog = {
        "@type": "OfferCatalog",
        "name": "Ayodhya Pilgrimage Tour Packages & Darshan Services",
        "itemListElement": [
            {
                "@type": "Service",
                "name": "Ayodhya Same Day Tour Package",
                "url": "https://www.ayodhyadharshan.com/ayodhya-same-day-tour.html",
                "description": "1-day sacred pilgrimage covering Ram Mandir VIP darshan, Hanuman Garhi, and evening Saryu Maha Aarti.",
                "provider": {
                    "@id": "https://www.ayodhyadharshan.com/#org"
                }
            },
            {
                "@type": "Service",
                "name": "Ayodhya Tour Package (2N/3D)",
                "url": "https://www.ayodhyadharshan.com/ayodhya-tour-package.html",
                "description": "3 days / 2 nights complete Ayodhya darshan covering Ram Janmabhoomi, Hanuman Garhi, Kanak Bhawan, 3-star hotel and private AC cab.",
                "provider": {
                    "@id": "https://www.ayodhyadharshan.com/#org"
                }
            },
            {
                "@type": "Service",
                "name": "Ayodhya Varanasi Tour Package",
                "url": "https://www.ayodhyadharshan.com/ayodhya-varanasi-tour-package.html",
                "description": "4 days / 3 nights pilgrimage covering Ayodhya Ram Mandir and Kashi Vishwanath with Ganga Aarti.",
                "provider": {
                    "@id": "https://www.ayodhyadharshan.com/#org"
                }
            },
            {
                "@type": "Service",
                "name": "Ayodhya Prayagraj Varanasi Tour Package",
                "url": "https://www.ayodhyadharshan.com/ayodhya-prayagraj-varanasi-tour-package.html",
                "description": "5 days / 4 nights holy circuit covering Ayodhya Ram Mandir, Prayagraj Triveni Sangam and Kashi Vishwanath.",
                "provider": {
                    "@id": "https://www.ayodhyadharshan.com/#org"
                }
            },
            {
                "@type": "Service",
                "name": "Ayodhya Prayagraj Chitrakoot Varanasi Tour Package",
                "url": "https://www.ayodhyadharshan.com/ayodhya-prayagraj-chitrakoot-varanasi-tour-package.html",
                "description": "6 days / 5 nights across Ayodhya, Prayagraj, Chitrakoot and Varanasi sacred sites.",
                "provider": {
                    "@id": "https://www.ayodhyadharshan.com/#org"
                }
            },
            {
                "@type": "Service",
                "name": "Full Ramayana Circuit Tour Package",
                "url": "https://www.ayodhyadharshan.com/full-ramayana-circuit-tour-package.html",
                "description": "8 days / 7 nights comprehensive pilgrimage across Ayodhya, Naimisharanya, Prayagraj, Chitrakoot, Varanasi and Vindhyachal.",
                "provider": {
                    "@id": "https://www.ayodhyadharshan.com/#org"
                }
            },
            {
                "@type": "Service",
                "name": "Mathura Vrindavan Tour Package",
                "url": "https://www.ayodhyadharshan.com/mathura-vrindavan-tour-package.html",
                "description": "3 days / 2 nights covering Mathura, Vrindavan and Govardhan in Braj Bhoomi.",
                "provider": {
                    "@id": "https://www.ayodhyadharshan.com/#org"
                }
            }
        ]
    }

    travel_agency["hasOfferCatalog"] = offer_catalog

    # Now @graph only needs TravelAgency (no standalone e-commerce ItemList triggering Merchant listing)
    new_graph = [travel_agency]
    new_data = {
        "@context": "https://schema.org",
        "@graph": new_graph
    }

    new_json_text = json.dumps(new_data, indent=2, ensure_ascii=False)
    new_block = f'<script type="application/ld+json">\n{new_json_text}\n</script>'
    html = html.replace(raw_block, new_block)

    with open(index_file, "w", encoding="utf-8") as f:
        f.write(html)
    print("✅ Successfully cleaned homepage schema: TravelAgency with hasOfferCatalog (0 e-commerce merchant errors)")

if __name__ == "__main__":
    clean_homepage_schema()
