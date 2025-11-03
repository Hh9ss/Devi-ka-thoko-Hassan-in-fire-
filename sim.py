#!/usr/bin/env python3
# sim_owner_checker.py
# Author: Hassan
# Demo SIM Owner Details Checker (Legal-safe example)

import json
import re
import sys
import time
from datetime import datetime

try:
    import requests
except ImportError:
    requests = None

# -----------------------------------------------------
# 🔰 جب پروگرام شروع ہوگا، یہ حسان کا نام اوپر دکھائے گا
# -----------------------------------------------------
def show_header():
    print("=" * 50)
    print("💠            🌟 حسان SIM Checker 🌟             💠")
    print("=" * 50)
    print("Developed by: Hassan (Demo Educational Script)\n")


def normalize_number(raw: str) -> str:
    s = raw.strip()
    s = re.sub(r"[^\d\+]", "", s)
    if s.startswith("+91") and len(s) >= 13:
        s = s[3:]
    if s.startswith("91") and len(s) == 12:
        s = s[2:]
    if s.startswith("0") and len(s) == 11:
        s = s[1:]
    return s


def validate_mobile(mobile: str) -> bool:
    return bool(re.fullmatch(r"\d{10}", mobile))


def get_demo_data(mobile_number: str) -> dict:
    return {
        "mobile_number": mobile_number,
        "telecom_operator": "Jio",
        "circle": "Delhi",
        "sim_type": "4G",
        "connection_type": "Prepaid",
        "activation_date": "15-01-2023",
        "status": "Active",
        "fetched_at": datetime.utcnow().isoformat() + "Z",
    }


def pretty_print_result(data: dict) -> None:
    print("\n✅ SIM Owner Details")
    print("=" * 40)
    print(f"📱 Mobile Number   : {data.get('mobile_number', 'N/A')}")
    print(f"🏢 Operator        : {data.get('telecom_operator', 'N/A')}")
    print(f"📍 Circle          : {data.get('circle', 'N/A')}")
    print(f"📶 SIM Type        : {data.get('sim_type', 'N/A')}")
    print(f"💳 Connection Type : {data.get('connection_type', 'N/A')}")
    print(f"📅 Activation Date : {data.get('activation_date', 'N/A')}")
    print(f"🔵 Status          : {data.get('status', 'N/A')}")
    print("=" * 40)


def get_sim_details(mobile_number: str) -> dict:
    # Demo only – no real API
    time.sleep(0.5)
    return get_demo_data(mobile_number)


def main():
    show_header()  # ← یہ لائن حسان کا header دکھاتی ہے

    print("⚠️  یہ صرف ڈیمو ڈیٹا ہے۔ اصلی SIM تفصیلات قانونی طور پر دستیاب نہیں ہوتی۔\n")

    while True:
        mobile = input("📞 موبائل نمبر درج کریں (10 ہندسوں کا): ").strip()
        if mobile.lower() in ("exit", "quit", "q"):
            print("\n👋 شکریہ، پروگرام بند ہو رہا ہے...")
            break

        mobile = normalize_number(mobile)
        if not validate_mobile(mobile):
            print("❌ براہ کرم درست 10 ہندسوں کا نمبر درج کریں۔")
            continue

        print("⏳ تفصیلات حاصل کی جا رہی ہیں...\n")
        result = get_sim_details(mobile)
        pretty_print_result(result)


if __name__ == "__main__":
    main()