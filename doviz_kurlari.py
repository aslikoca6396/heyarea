#!/usr/bin/env python3
"""
TCMB ve Piyasa Efektif Döviz Kurları Çekme Scripti
USD, EURO ve GBP için alış-satış kurlarını getirir.
"""

import requests
import xmltodict
from datetime import datetime


def get_tcmb_rates():
    """TCMB'nin günlük döviz kurlarını XML olarak çeker."""
    url = "https://www.tcmb.gov.tr/kurlar/today.xml"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        data = xmltodict.parse(response.content)
        rates = {}
        
        # Tarih bilgisi
        date_info = data['Tarih_Date']['@Date']
        print(f"\n📅 TCMB Kurları - {date_info}")
        print("-" * 40)
        
        # Para birimlerini bul
        currencies = data['Tarih_Date']['Currency']
        
        for currency in currencies:
            code = currency['@Kod']
            name = currency.get('Isim', '')
            
            # Alış ve Satış kurları (None kontrolü)
            buying_raw = currency.get('ForexBuying')
            selling_raw = currency.get('BanknoteSelling')
            
            if not buying_raw or not selling_raw:
                continue
            
            try:
                buying = float(buying_raw.replace(',', '.'))
                selling = float(selling_raw.replace(',', '.'))
            except (ValueError, AttributeError):
                continue
            
            if code in ['USD', 'EUR', 'GBP']:
                rates[code] = {
                    'name': name,
                    'buying': buying,
                    'selling': selling
                }
                print(f"{code} ({name}):")
                print(f"  💵 Alış:  {buying:.4f} TL")
                print(f"  💸 Satış: {selling:.4f} TL")
        
        return rates
    
    except Exception as e:
        print(f"❌ TCMB verisi çekilemedi: {e}")
        return None


def get_market_rates():
    """
    Piyasa efektif kurları için alternatif kaynak.
    Not: Gerçek zamanlı piyasa verileri genellikle API anahtarı gerektirir.
    Bu örnek için TCMB verilerini baz alıyoruz.
    """
    print("\n📊 Piyasa Efektif Kurları")
    print("-" * 40)
    print("ℹ️  Gerçek zamanlı piyasa verileri için API anahtarı gereklidir.")
    print("   Örnek servisler: ExchangeRate-API, Fixer.io, CurrencyAPI")
    print("   TCMB kurları referans alınmıştır.\n")


def main():
    print("=" * 50)
    print("💱 Günlük Döviz Kurları Raporu")
    print("=" * 50)
    
    # TCMB Kurları
    tcmb_rates = get_tcmb_rates()
    
    # Piyasa Bilgisi
    get_market_rates()
    
    if tcmb_rates:
        print("\n✅ Veriler başarıyla çekildi!")
        print(f"🕒 Çekilme zamanı: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    else:
        print("\n⚠️  Bazı veriler çekilemedi.")


if __name__ == "__main__":
    main()
