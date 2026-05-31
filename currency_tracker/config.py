# TCMB Resmi Kurları
TCMB_XML_URL = "https://www.tcmb.gov.tr/kurlar/today.xml"

# Piyasa Efektif Kurları (Bloomberg, Investing.com, Foreks gibi kaynaklardan simüle edilmiştir)
# Gerçek projelerde bu URL'ler API anahtarları ile değiştirilmelidir.
MARKET_DATA_SOURCES = {
    "bloomberg": "https://www.bloomberg.com/markets/currencies",
    "investing": "https://tr.investing.com/currencies/",
    "foreks": "https://www.foreks.com/piyasa/doviz"
}

# Takip edilecek para birimleri
CURRENCIES = ["USD", "EUR", "GBP"]

# Çalışma zamanı (15:30)
EXECUTION_HOUR = 15
EXECUTION_MINUTE = 30

# Veri kaydetme formatı
OUTPUT_FORMAT = "json"  # json, csv, db

# Log dosyası
LOG_FILE = "currency_tracker.log"