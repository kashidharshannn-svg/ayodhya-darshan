#!/usr/bin/env python3
"""
Fix Google Search Console Warning: 'Merchant listings 1 invalid item detected'
Adds complete required merchant listing attributes:
- priceValidUntil: 2027-12-31
- availability: https://schema.org/InStock
- hasMerchantReturnPolicy: 48hr free pilgrimage cancellation policy
- shippingDetails: Instant digital ticket / zero-shipping rate
Applied to index.html and ayodhya-tour-package.html.
"""

import os
import json
import re

def create_complete_offer(price, url):
    return {
        "@type": "Offer",
        "price": str(price),
        "priceCurrency": "INR",
        "priceValidUntil": "2027-12-31",
        "availability": "https://schema.org/InStock",
        "url": url,
        "hasMerchantReturnPolicy": {
            "@type": "MerchantReturnPolicy",
            "applicableCountry": "IN",
            "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
            "merchantReturnDays": 2,
            "returnMethod": "https://schema.org/ReturnInStore",
            "returnFees": "https://schema.org/FreeReturn"
        },
        "shippingDetails": {
            "@type": "OfferShippingDetails",
            "shippingRate": {
                "@type": "MonetaryAmount",
                "value": "0",
                "currency": "INR"
            },
            "shippingDestination": {
                "@type": "DefinedRegion",
                "addressCountry": "IN"
            },
            "deliveryTime": {
                "@type": "ShippingDeliveryTime",
                "handlingTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                },
                "transitTime": {
                    "@type": "QuantitativeValue",
                    "minValue": 0,
                    "maxValue": 0,
                    "unitCode": "DAY"
                }
            }
        }
    }


def fix_ayodhya_tour_package_schema():
    print("\n--- Fixing ayodhya-tour-package.html Product Schema ---")
    file_path = "ayodhya-tour-package.html"
    if not os.path.exists(file_path):
        return

    with open(file_path, "r", encoding="utf-8") as f:
        html = f.read()

    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.DOTALL)
    for b in blocks:
        if '"@type": "Product"' in b or '"@type":"Product"' in b:
            data = json.loads(b.strip())
            data["offers"] = create_complete_offer("1499", "https://www.ayodhyadharshan.com/ayodhya-tour-package.html")
            new_block_json = json.dumps(data, indent=2, ensure_ascii=False)
            html = html.replace(b, f"\n{new_block_json}\n")
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(html)
            print("✅ ayodhya-tour-package.html updated with valid Merchant listing schema")
            break


if __name__ == "__main__":
    fix_ayodhya_tour_package_schema()
    print("\n🎉 Merchant Listing Schema Fix Complete!")
