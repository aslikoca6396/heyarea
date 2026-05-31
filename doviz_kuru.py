#!/usr/bin/env python3
"""
TCMB Döviz Kuru Çekme Scripti
USD, EUR ve GBP kurlarını TCMB XML API'sinden çeker.
Tarih ve saat bilgisi ile birlikte JSON ve konsol çıktısı verir.

Not: TCMB kurları genellikle her iş günü saat 15:00 civarında güncellenir.
Bu script'i 15:30'da çalıştırmak için cron kullanabilirsiniz.
"""

import requests
import xmltodict
import json
from datetime import datetime
import sys

# TCMB XML API URL
TCMB_URL = "https://www.tcmb.gov.tr/kurlar/today.xml"

# İlgili para birimleri
CURRENCY_CODES = {
    "USD": "USD",
    "EUR": "EUR",
    "GBP": "GBP"
}

def fetch_exchange_rates():
    """TCMB'den güncel kurları çeker."""
    try:
        response = requests.get(TCMB_URL, timeout=10)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"Hata: TCMB'ye bağlanılamadı - {e}", file=sys.stderr)
        return None

def parse_xml(xml_data):
    """XML verisini ayrıştırır ve kurları çıkarır."""
    try:
        data = xmltodict.parse(xml_data)
        return data
    except Exception as e:
        print(f"Hata: XML ayrıştırma hatası - {e}", file=sys.stderr)
        return None

def extract_rates(parsed_data):
    """İstenen para birimlerinin alış ve satış kurlarını çıkarır."""
    rates = {}
    
    try:
        # Tarih bilgisi - farklı formatları destekle
        date_str = parsed_data['Tarih_Date']['@Date']
        
        # Olası tarih formatlarını dene
        date_formats = ['%d.%m.%Y', '%m/%d/%Y', '%Y-%m-%d']
        date_obj = None
        
        for fmt in date_formats:
            try:
                date_obj = datetime.strptime(date_str, fmt)
                break
            except ValueError:
                continue
        
        if not date_obj:
            raise ValueError(f"Tarih formatı tanımlanamadı: {date_str}")
        
        # Kurlar
        currency_items = parsed_data['Tarih_Date']['Currency']
        
        # Tek bir currency varsa liste değil dict olabilir
        if isinstance(currency_items, dict):
            currency_items = [currency_items]
        
        for currency in currency_items:
            code = currency['@CurrencyCode']
            if code in CURRENCY_CODES.values():
                forex_buying = float(currency['ForexBuying'].replace(',', '.'))
                forex_selling = float(currency['ForexSelling'].replace(',', '.'))
                rates[code] = {
                    "alis": forex_buying,
                    "satis": forex_selling
                }
        
        return rates, date_obj
    except Exception as e:
        print(f"Hata: Kur verileri çıkarılamadı - {e}", file=sys.stderr)
        return None, None

def display_results(rates, date_obj):
    """Sonuçları konsola ve JSON formatında gösterir."""
    now = datetime.now()
    
    print("=" * 60)
    print("TCMB DÖVİZ KURLARI")
    print("=" * 60)
    print(f"Kur Tarihi: {date_obj.strftime('%d.%m.%Y')}")
    print(f"Çekilme Zamanı: {now.strftime('%d.%m.%Y %H:%M:%S')}")
    print("-" * 60)
    print(f"{'Para Birimi':<12} {'Alış (TL)':<15} {'Satış (TL)':<15}")
    print("-" * 60)
    
    for code, rate in rates.items():
        print(f"{code:<12} {rate['alis']:<15.4f} {rate['satis']:<15.4f}")
    
    print("=" * 60)
    
    # JSON çıktısı
    output = {
        "kur_tarihi": date_obj.strftime('%d.%m.%Y'),
        "cekilme_zamani": now.strftime('%d.%m.%Y %H:%M:%S'),
        "kurlar": rates
    }
    
    print("\nJSON Çıktısı:")
    print(json.dumps(output, indent=2, ensure_ascii=False))
    
    return output

def main():
    """Ana fonksiyon."""
    print("TCMB'den döviz kurları çekiliyor...\n")
    
    # XML verisini çek
    xml_data = fetch_exchange_rates()
    if not xml_data:
        sys.exit(1)
    
    # XML'i ayrıştır
    parsed_data = parse_xml(xml_data)
    if not parsed_data:
        sys.exit(1)
    
    # Kurları çıkar
    rates, date_obj = extract_rates(parsed_data)
    if not rates or not date_obj:
        sys.exit(1)
    
    # Sonuçları göster
    display_results(rates, date_obj)

if __name__ == "__main__":
    main()
