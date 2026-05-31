"""
PROFESYONEL VERİ KAYNAKLARI ENTEGRASYONU
==========================================

Bloomberg, Reuters, Investing.com gibi kaynaklardan gerçek veri çekmek için
aşağıdaki API'ler kullanılabilir:

1. BLOOMBERG API (Ücretli - Kurumsal)
   - Bloomberg Terminal API
   - Bloomberg Anywhere
   - Web scraping yerine resmi API kullanılmalı
   
2. EXCHANGE RATES API (Ücretsiz/Freemium)
   - https://exchangeratesapi.io/
   - https://api.exchangerate.host/
   
3. FIXER.IO (Freemium)
   - https://fixer.io/
   
4. CURRENCY LAYER (Freemium)
   - https://currencylayer.com/
   
5. OPEN EXCHANGE RATES (Freemium)
   - https://openexchangerates.org/
   
6. TWELVE DATA (Freemium - Forex)
   - https://twelvedata.com/
   
7. ALPHA VANTAGE (Ücretsiz/Freemium)
   - https://www.alphavantage.co/
   
8. FINNHUB (Freemium)
   - https://finnhub.io/
   
9. YAHOO FINANCE (Ücretsiz - unofficial API)
   - yfinance kütüphanesi ile
"""

import requests
from datetime import datetime
from typing import Dict, Optional
import os

class ProfessionalDataSources:
    """Profesyonel veri kaynakları için sınıf"""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv('CURRENCY_API_KEY')
        self.session = requests.Session()
        
    def get_yahoo_finance_rates(self) -> Dict:
        """Yahoo Finance'den döviz kurları (yfinance kütüphanesi ile)"""
        try:
            import yfinance as yf
            
            currency_pairs = {
                'USDTRY=X': 'USD',
                'EURTRY=X': 'EUR',
                'GBPTRY=X': 'GBP'
            }
            
            rates = {}
            for pair, currency in currency_pairs.items():
                ticker = yf.Ticker(pair)
                data = ticker.history(period='1d')
                
                if not data.empty:
                    current_price = data['Close'].iloc[-1]
                    rates[currency] = {
                        'buying': current_price * 0.998,  # Yaklaşık alış
                        'selling': current_price * 1.002,  # Yaklaşık satış
                        'source': 'Yahoo Finance',
                        'update_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                    }
            
            return rates
        except ImportError:
            print("⚠️  yfinance kütüphanesi yüklü değil: pip install yfinance")
            return {}
        except Exception as e:
            print(f"Yahoo Finance hatası: {str(e)}")
            return {}
    
    def get_twelve_data_rates(self) -> Dict:
        """Twelve Data API'den forex verileri"""
        if not self.api_key:
            print("⚠️  Twelve Data API anahtarı gerekli")
            return {}
        
        try:
            symbols = ['USDTRY', 'EURTRY', 'GBPTRY']
            rates = {}
            
            for symbol in symbols:
                url = f"https://api.twelvedata.com/price"
                params = {
                    'symbol': symbol,
                    'apikey': self.api_key
                }
                
                response = self.session.get(url, params=params, timeout=10)
                data = response.json()
                
                if 'price' in data:
                    price = float(data['price'])
                    currency = symbol[:3]
                    rates[currency] = {
                        'buying': price * 0.998,
                        'selling': price * 1.002,
                        'source': 'Twelve Data',
                        'update_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                    }
            
            return rates
        except Exception as e:
            print(f"Twelve Data hatası: {str(e)}")
            return {}
    
    def get_alpha_vantage_rates(self) -> Dict:
        """Alpha Vantage API'den forex verileri"""
        if not self.api_key:
            print("⚠️  Alpha Vantage API anahtarı gerekli")
            return {}
        
        try:
            currency_pairs = {
                'USD': 'USDTRY',
                'EUR': 'EURTRY',
                'GBP': 'GBPTRY'
            }
            
            rates = {}
            for currency, pair in currency_pairs.items():
                url = "https://www.alphavantage.co/query"
                params = {
                    'function': 'CURRENCY_EXCHANGE_RATE',
                    'from_currency': currency,
                    'to_currency': 'TRY',
                    'apikey': self.api_key
                }
                
                response = self.session.get(url, params=params, timeout=10)
                data = response.json()
                
                if 'Realtime Currency Exchange Rate' in data:
                    rate_data = data['Realtime Currency Exchange Rate']
                    price = float(rate_data['5. Exchange Rate'])
                    rates[currency] = {
                        'buying': price * 0.998,
                        'selling': price * 1.002,
                        'source': 'Alpha Vantage',
                        'update_date': rate_data.get('6. Last Refreshed', '')
                    }
            
            return rates
        except Exception as e:
            print(f"Alpha Vantage hatası: {str(e)}")
            return {}
    
    def get_all_market_rates(self) -> Dict:
        """Tüm piyasa kaynaklarını birleştir"""
        all_rates = {}
        
        # Yahoo Finance (API key gerekmez)
        yahoo_rates = self.get_yahoo_finance_rates()
        if yahoo_rates:
            all_rates['yahoo'] = yahoo_rates
        
        # Twelve Data (API key gerekir)
        twelve_rates = self.get_twelve_data_rates()
        if twelve_rates:
            all_rates['twelve_data'] = twelve_rates
        
        # Alpha Vantage (API key gerekir)
        alpha_rates = self.get_alpha_vantage_rates()
        if alpha_rates:
            all_rates['alpha_vantage'] = alpha_rates
        
        return all_rates


def demo():
    """Demo çalıştırma"""
    print("="*60)
    print("PROFESYONEL VERİ KAYNAKLARI DEMO")
    print("="*60)
    
    scraper = ProfessionalDataSources()
    
    # Yahoo Finance'ten veri çek (API key gerekmez)
    print("\n📈 Yahoo Finance verileri çekiliyor...")
    yahoo_rates = scraper.get_yahoo_finance_rates()
    
    for currency, data in yahoo_rates.items():
        print(f"\n{currency}:")
        print(f"  Alış:  {data['buying']:.4f} TL")
        print(f"  Satış: {data['selling']:.4f} TL")
        print(f"  Kaynak: {data['source']}")
    
    print("\n" + "="*60)
    print("💡 NOT: Gerçek projelerde aşağıdakileri yapın:")
    print("  1. API anahtarları alın (Twelve Data, Alpha Vantage)")
    print("  2. .env dosyasına API anahtarlarını ekleyin")
    print("  3. Bloomberg Terminal API kullanın (kurumsal)")
    print("  4. Verileri cache'leyin ve rate limit'e dikkat edin")
    print("="*60)


if __name__ == "__main__":
    demo()
