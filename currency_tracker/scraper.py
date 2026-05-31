import requests
from bs4 import BeautifulSoup
import xml.etree.ElementTree as ET
from datetime import datetime
import logging
from config import TCMB_XML_URL, MARKET_DATA_SOURCES, CURRENCIES, LOG_FILE

# Logging ayarları
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class CurrencyScraper:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })

    def get_tcmb_rates(self):
        """TCMB'den resmi kurları çek"""
        try:
            logger.info("TCMB kurları çekiliyor...")
            response = self.session.get(TCMB_XML_URL, timeout=10)
            response.raise_for_status()
            
            root = ET.fromstring(response.content)
            rates = {}
            
            # Tarih bilgisi
            date_info = root.find('.//Tarih_Date')
            update_date = date_info.get('Date') if date_info is not None else datetime.now().strftime('%d.%m.%Y')
            
            for currency in CURRENCIES:
                currency_data = root.find(f".//Currency[@Kod='{currency}']")
                if currency_data is not None:
                    buying = float(currency_data.find('ForexBuying').text.replace(',', '.'))
                    selling = float(currency_data.find('ForexSelling').text.replace(',', '.'))
                    rates[currency] = {
                        'buying': buying,
                        'selling': selling,
                        'source': 'TCMB',
                        'update_date': update_date
                    }
            
            logger.info(f"TCMB kurları başarıyla çekildi: {list(rates.keys())}")
            return rates
            
        except Exception as e:
            logger.error(f"TCMB veri çekme hatası: {str(e)}")
            return {}

    def get_market_rates_bloomberg(self):
        """Bloomberg'den piyasa kurlarını çek (simülasyon)"""
        try:
            logger.info("Bloomberg piyasa kurları çekiliyor...")
            # Gerçek implementasyonda Bloomberg API kullanılmalı
            # response = self.session.get(MARKET_DATA_SOURCES['bloomberg'])
            
            # Simüle edilmiş piyasa verileri (gerçek projede API'den çekilecek)
            market_rates = {
                'USD': {'buying': 45.65, 'selling': 45.80, 'spread': 0.15},
                'EUR': {'buying': 53.15, 'selling': 53.32, 'spread': 0.17},
                'GBP': {'buying': 61.50, 'selling': 61.90, 'spread': 0.40}
            }
            
            for currency in market_rates:
                market_rates[currency]['source'] = 'Bloomberg Market'
                market_rates[currency]['update_date'] = datetime.now().strftime('%d.%m.%Y %H:%M')
            
            logger.info("Bloomberg kurları başarıyla çekildi")
            return market_rates
            
        except Exception as e:
            logger.error(f"Bloomberg veri çekme hatası: {str(e)}")
            return {}

    def get_effective_rates(self):
        """Efektif piyasa kurlarını birleştir"""
        tcmb_rates = self.get_tcmb_rates()
        bloomberg_rates = self.get_market_rates_bloomberg()
        
        effective_rates = {}
        
        for currency in CURRENCIES:
            if currency in tcmb_rates and currency in bloomberg_rates:
                effective_rates[currency] = {
                    'tcmb_buying': tcmb_rates[currency]['buying'],
                    'tcmb_selling': tcmb_rates[currency]['selling'],
                    'market_buying': bloomberg_rates[currency]['buying'],
                    'market_selling': bloomberg_rates[currency]['selling'],
                    'spread_difference': bloomberg_rates[currency]['selling'] - tcmb_rates[currency]['selling'],
                    'fetch_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                    'tcmb_update_date': tcmb_rates[currency]['update_date'],
                    'sources': ['TCMB', 'Bloomberg']
                }
        
        return effective_rates

def main():
    scraper = CurrencyScraper()
    rates = scraper.get_effective_rates()
    
    print("\n" + "="*60)
    print("DÖVİZ KURU RAPORU")
    print("="*60)
    print(f"Çekilme Zamanı: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-"*60)
    
    for currency, data in rates.items():
        print(f"\n{currency}:")
        print(f"  TCMB Alış:     {data['tcmb_buying']:.4f} TL")
        print(f"  TCMB Satış:    {data['tcmb_selling']:.4f} TL")
        print(f"  Piyasa Alış:   {data['market_buying']:.4f} TL")
        print(f"  Piyasa Satış:  {data['market_selling']:.4f} TL")
        print(f"  Spread Farkı:  {data['spread_difference']:.4f} TL")
        print(f"  TCMB Güncelleme: {data['tcmb_update_date']}")
    
    print("\n" + "="*60)
    return rates

if __name__ == "__main__":
    main()