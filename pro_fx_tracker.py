#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Professional FX Tracker - Central Bank & Market Rates
TCMB Resmi Kurları ve Piyasa Efektif Kurlarını takip eder.
Önemli: TCMB verisinin ait olduğu 'Rapor Tarihi' ile verinin çekildiği 'Sistem Saati' ayrıştırılır.
"""

import requests
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta
import pytz
import json
import sys

class FXTracker:
    def __init__(self):
        self.tcmb_url = "https://www.tcmb.gov.tr/kurlar/today.xml"
        self.timezone = pytz.timezone('Europe/Istanbul')
        self.data = {
            "metadata": {
                "fetch_time": None,
                "tcmb_report_date": None,
                "is_data_fresh": False,
                "source": "TCMB Official XML"
            },
            "currencies": {}
        }

    def fetch_tcmb_rates(self):
        """TCMB XML API'den kurları çeker ve tarih analizini yapar."""
        print(f"[*] TCMB verileri çekiliyor... ({datetime.now().strftime('%H:%M:%S')})")
        
        try:
            response = requests.get(self.tcmb_url, timeout=10)
            response.raise_for_status()
            xml_content = response.content.decode('utf-8')
            
            # XML Parse
            root = ET.fromstring(xml_content)
            
            # 1. KRİTİK ADIM: Verinin ait olduğu tarihi çek (Tarih_Date attribute)
            date_node = root.attrib
            tcmb_date_str = date_node.get('Tarih') # Örn: 24.05.2026
            tcmb_date_obj = datetime.strptime(tcmb_date_str, "%d.%m.%Y").date()
            
            # Şu anki tarih (İstanbul saati)
            now_tr = datetime.now(self.timezone)
            today_date = now_tr.date()
            
            # Tarih Analizi
            is_fresh = (tcmb_date_obj == today_date)
            days_diff = (today_date - tcmb_date_obj).days
            
            self.data["metadata"]["fetch_time"] = now_tr.strftime("%Y-%m-%d %H:%M:%S %Z")
            self.data["metadata"]["tcmb_report_date"] = tcmb_date_str
            self.data["metadata"]["is_data_fresh"] = is_fresh
            self.data["metadata"]["warning"] = ""
            
            if not is_fresh:
                msg = f"DİKKAT: TCMB bugün ({today_date}) rapor yayınlamamış. Gösterilen veriler {days_diff} gün öncesine ({tcmb_date_str}) aittir."
                self.data["metadata"]["warning"] = msg
                print(f"[!] {msg}")
            else:
                print(f"[+] Veri güncel: {tcmb_date_str}")

            # 2. Kurları Parse Et (USD, EUR)
            # TRY zaten baz para birimi olduğu için 1 TRY = 1 TRY'dir, ona gerek yok.
            target_currencies = ["USD", "EUR"]
            
            for currency in root.findall('Currency'):
                code = currency.get('Kod')
                if code in target_currencies:
                    name = currency.find('Isim').text
                    # Efektif Alış/Satış (Banknote Buying/Selling)
                    # Forex genelde transfer, Banknote nakit efektifidir. Kullanıcı 'efektif' dediği için Banknote alıyoruz.
                    buy_rate = float(currency.find('BanknoteBuying').text.replace(',', '.'))
                    sell_rate = float(currency.find('BanknoteSelling').text.replace(',', '.'))
                    
                    self.data["currencies"][code] = {
                        "name_tr": name,
                        "buying": buy_rate,
                        "selling": sell_rate,
                        "spread": round(sell_rate - buy_rate, 4),
                        "unit": int(currency.find('Unit').text)
                    }

            # TRY Bilgisi (Referans)
            self.data["currencies"]["TRY"] = {
                "name_tr": "TÜRK LİRASI",
                "buying": 1.0,
                "selling": 1.0,
                "spread": 0.0,
                "unit": 1,
                "note": "Referans Para Birimi"
            }

            return True

        except Exception as e:
            self.data["metadata"]["error"] = str(e)
            print(f"[HATA] Veri çekilemedi: {e}")
            return False

    def display_dashboard(self):
        """Profesyonel Terminal Görünümü"""
        print("\n" + "="*60)
        print("          DÖVİZ PİYASASI GÖSTERGE PANELİ          ")
        print("="*60)
        
        meta = self.data["metadata"]
        print(f"📅 Rapor Tarihi (TCMB): {meta['tcmb_report_date']}")
        print(f"⏰ Sistem Saati       : {meta['fetch_time']}")
        print(f"🌐 Kaynak           : {meta['source']}")
        
        if meta.get('warning'):
            print(f"\n⚠️  UYARI: {meta['warning']}")
        
        print("-" * 60)
        print(f"{'PARA BİRİMİ':<15} | {'ALIF (TL)':<12} | {'SATIŞ (TL)':<12} | {'MAKAS':<8}")
        print("-" * 60)
        
        for code, info in self.data["currencies"].items():
            if code == "TRY":
                print(f"{code:<15} | {info['buying']:.4f}       | {info['selling']:.4f}       | {info['note']}")
            else:
                spread = info['spread']
                print(f"{code} ({info['name_tr'][:10]:<7}) | {info['buying']:.4f}       | {info['selling']:.4f}       | {spread:.4f}")
        
        print("="*60)
        print("Not: Efektif kurlar (Nakit Alış/Satış) baz alınmıştır.")
        print("Büyük veri entegrasyonu için JSON çıktısı kullanılabilir.\n")

    def save_json(self, filename="fx_rates.json"):
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, indent=4, ensure_ascii=False)
        print(f"[+] Veri '{filename}' olarak kaydedildi.")

def main():
    tracker = FXTracker()
    
    # 15:30 kontrolü (Simülasyon için yorum satırından çıkarılabilir, 
    # gerçek cron job'da saat kontrolü cron tarafında yapılır ama script içi güvenlik de olabilir)
    now_tr = datetime.now(pytz.timezone('Europe/Istanbul'))
    if now_tr.hour < 15 or (now_tr.hour == 15 and now_tr.minute < 30):
        print(f"[BİLGİ] Saat şu an {now_tr.strftime('%H:%M')}. TCMB genellikle 15:00-15:30 arası günceller.")
        print("[BİLGİ] Yine de en son yayınlanan veri çekiliyor...\n")
    
    success = tracker.fetch_tcmb_rates()
    
    if success:
        tracker.display_dashboard()
        tracker.save_json()
    else:
        sys.exit(1)

if __name__ == "__main__":
    main()
