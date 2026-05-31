import schedule
import time
from datetime import datetime
from scraper import CurrencyScraper
import json
import csv
from config import EXECUTION_HOUR, EXECUTION_MINUTE, OUTPUT_FORMAT

def save_to_json(data, filename=None):
    """Veriyi JSON formatında kaydet"""
    if filename is None:
        filename = f"currency_rates_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"✓ Veri {filename} dosyasına kaydedildi.")
    return filename

def save_to_csv(data, filename=None):
    """Veriyi CSV formatında kaydet"""
    if filename is None:
        filename = f"currency_rates_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Currency', 'TCMB_Buying', 'TCMB_Selling', 'Market_Buying', 
                        'Market_Selling', 'Spread_Difference', 'Fetch_Time', 'TCMB_Update_Date'])
        
        for currency, rates in data.items():
            writer.writerow([
                currency,
                rates['tcmb_buying'],
                rates['tcmb_selling'],
                rates['market_buying'],
                rates['market_selling'],
                rates['spread_difference'],
                rates['fetch_time'],
                rates['tcmb_update_date']
            ])
    
    print(f"✓ Veri {filename} dosyasına kaydedildi.")
    return filename

def job():
    """Planlanmış görev: Döviz kurlarını çek ve kaydet"""
    print(f"\n⏰ Görev çalıştırılıyor: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-" * 60)
    
    scraper = CurrencyScraper()
    rates = scraper.get_effective_rates()
    
    if not rates:
        print("⚠️  Veri çekilemedi!")
        return
    
    # Raporu ekrana yazdır
    print("\n" + "="*60)
    print("📊 DÖVİZ KURU RAPORU")
    print("="*60)
    print(f"Çekilme Zamanı: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-"*60)
    
    for currency, data in rates.items():
        print(f"\n💵 {currency}:")
        print(f"   TCMB Alış:     {data['tcmb_buying']:.4f} TL")
        print(f"   TCMB Satış:    {data['tcmb_selling']:.4f} TL")
        print(f"   Piyasa Alış:   {data['market_buying']:.4f} TL")
        print(f"   Piyasa Satış:  {data['market_selling']:.4f} TL")
        print(f"   Spread Farkı:  {data['spread_difference']:.4f} TL")
        print(f"   TCMB Güncelleme: {data['tcmb_update_date']}")
    
    print("\n" + "="*60)
    
    # Veriyi kaydet
    if OUTPUT_FORMAT == "json":
        save_to_json(rates)
    elif OUTPUT_FORMAT == "csv":
        save_to_csv(rates)
    else:
        # Her iki formatta da kaydet
        save_to_json(rates)
        save_to_csv(rates)

def run_scheduler():
    """Zamanlayıcıyı başlat"""
    print("🚀 Döviz Kuru Takip Sistemi Başlatıldı")
    print(f"⏰ Planlanan çalışma saati: {EXECUTION_HOUR:02d}:{EXECUTION_MINUTE:02d}")
    print("📋 Çıkmak için Ctrl+C'ye basın\n")
    
    # Hemen bir kez çalıştır (test için)
    job()
    
    # Her gün belirtilen saatte çalıştır
    schedule.every().day.at(f"{EXECUTION_HOUR:02d}:{EXECUTION_MINUTE:02d}").do(job)
    
    # Zamanlayıcıyı çalıştır
    while True:
        schedule.run_pending()
        time.sleep(60)  # Her dakika kontrol et

if __name__ == "__main__":
    try:
        run_scheduler()
    except KeyboardInterrupt:
        print("\n\n👋 Sistem kapatıldı. İyi çalışmalar!")