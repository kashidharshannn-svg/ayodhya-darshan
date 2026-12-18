import os
import re
import json

ROOT_DIR = "/Users/rishabhjaiswal/ayodhya-darshan"

def clean_script_content(d, filename):
    slug = filename.replace("./", "")
    page_url = f"https://www.ayodhyadharshan.com/{slug}"
    
    # Extract existing properties
    name = d.get("name", "Ayodhya Tour Package")
    desc = d.get("description", "Complete Ayodhya Darshan and pilgrimage tour package.")
    rating = d.get("aggregateRating", {
        "@type": "AggregateRating",
        "ratingValue": "4.9",
        "reviewCount": "184"
    })
    
    # Extract price
    price = "1499"
    offers = d.get("offers", {})
    if isinstance(offers, dict):
        if "price" in offers:
            price = str(offers["price"])
        elif "lowPrice" in offers:
            price = str(offers["lowPrice"])
    elif isinstance(offers, list) and len(offers) > 0 and isinstance(offers[0], dict):
        price = str(offers[0].get("price", "1499"))

    agency_schema = {
        "@context": "https://schema.org",
        "@type": "TravelAgency",
        "name": f"Ayodhya Dharshan - {name}",
        "url": page_url,
        "telephone": "+91 92352 22399",
        "image": "https://www.ayodhyadharshan.com/assets/destinations/ram-mandir.webp",
        "priceRange": "₹1,499 - ₹31,900",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Near RTO Office, Ayodhya Bypass Road",
            "addressLocality": "Ayodhya",
            "addressRegion": "Uttar Pradesh",
            "postalCode": "224123",
            "addressCountry": "IN"
        },
        "aggregateRating": rating,
        "makesOffer": {
            "@type": "Offer",
            "name": name,
            "description": desc,
            "price": price,
            "priceCurrency": "INR",
            "priceValidUntil": "2027-12-31",
            "availability": "https://schema.org/InStock",
            "url": page_url
        }
    }
    return agency_schema

def clean_graph_item(item, filename):
    slug = filename.replace("./", "")
    page_url = f"https://www.ayodhyadharshan.com/{slug}"
    
    name = item.get("name", "Ayodhya Pilgrimage Package")
    desc = item.get("description", "Sacred pilgrimage tour package with AC cabs, hotel stays, and darshan assistance.")
    rating = item.get("aggregateRating", {
        "@type": "AggregateRating",
        "ratingValue": "4.9",
        "reviewCount": "120"
    })
    
    price = "2900"
    offers = item.get("offers", {})
    if isinstance(offers, dict):
        if "price" in offers:
            price = str(offers["price"])
        elif "lowPrice" in offers:
            price = str(offers["lowPrice"])
    elif isinstance(offers, list) and len(offers) > 0 and isinstance(offers[0], dict):
        price = str(offers[0].get("price", "2900"))

    cleaned_item = {
        "@type": "TravelAgency",
        "name": f"Ayodhya Dharshan - {name}",
        "url": page_url,
        "telephone": "+91 92352 22399",
        "image": "https://www.ayodhyadharshan.com/assets/destinations/ram-mandir.webp",
        "priceRange": "₹1,499 - ₹31,900",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Near RTO Office, Ayodhya Bypass Road",
            "addressLocality": "Ayodhya",
            "addressRegion": "Uttar Pradesh",
            "postalCode": "224123",
            "addressCountry": "IN"
        },
        "aggregateRating": rating,
        "makesOffer": {
            "@type": "Offer",
            "name": name,
            "description": desc,
            "price": price,
            "priceCurrency": "INR",
            "priceValidUntil": "2027-12-31",
            "availability": "https://schema.org/InStock",
            "url": page_url
        }
    }
    return cleaned_item

def process_file(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        html = f.read()

    fname = os.path.basename(filepath)
    if '"Product"' not in html:
        return False

    modified = False

    # Find all ld+json script blocks
    pattern = re.compile(r'(<script\s+type=["\']application/ld\+json["\']>)(.*?)(</script>)', re.DOTALL)
    
    def replace_script(match):
        nonlocal modified
        prefix = match.group(1)
        raw_json = match.group(2).strip()
        suffix = match.group(3)
        
        if '"Product"' not in raw_json:
            return match.group(0)

        try:
            data = json.loads(raw_json)
        except Exception as e:
            print(f"Error parsing JSON in {fname}: {e}")
            return match.group(0)

        if data.get("@type") == "Product":
            new_data = clean_script_content(data, fname)
            modified = True
            return f"{prefix}\n{json.dumps(new_data, indent=2, ensure_ascii=False)}\n{suffix}"
            
        elif "@graph" in data:
            has_prod = False
            new_graph = []
            for item in data["@graph"]:
                if item.get("@type") == "Product":
                    new_graph.append(clean_graph_item(item, fname))
                    has_prod = True
                else:
                    new_graph.append(item)
            if has_prod:
                data["@graph"] = new_graph
                modified = True
                return f"{prefix}\n{json.dumps(data, indent=2, ensure_ascii=False)}\n{suffix}"

        return match.group(0)

    new_html = pattern.sub(replace_script, html)
    
    # Also clean comment if there was <!-- Product Schema -->
    new_html = new_html.replace("<!-- Product Schema -->", "<!-- TravelAgency & Tour Schema -->")

    if modified:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(new_html)
        print(f"✅ Successfully converted Product schema in: {fname}")
        return True
    return False

def main():
    import glob
    count = 0
    for f in sorted(glob.glob(os.path.join(ROOT_DIR, "*.html"))):
        if process_file(f):
            count += 1
    print(f"\n🎉 Total files upgraded to clean TravelAgency schema: {count}")

if __name__ == "__main__":
    main()
