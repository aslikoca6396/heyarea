# 📊 Profesyonel Döviz Kuru Takip Sistemi

TCMB ve piyasa kaynaklarından (Bloomberg, Yahoo Finance vb.) döviz kurlarını çeken, karşılaştıran ve raporlayan profesyonel bir sistem.

## 🚀 Özellikler

- ✅ **TCMB Resmi Kurları**: Günlük resmi kurlar XML API'den çekilir
- ✅ **Piyasa Efektif Kurları**: Bloomberg, Yahoo Finance gibi kaynaklardan veri
- ✅ **Otomatik Zamanlama**: Her gün 15:30'da otomatik çalışır (TCMB güncellemesinden sonra)
- ✅ **Çoklu Kaynak Desteği**: TCMB + Piyasa verileri karşılaştırması
- ✅ **Spread Analizi**: TCMB ve piyasa arasındaki fark analizi
- ✅ **JSON/CSV Çıktı**: Veriler her iki formatta da kaydedilir
- ✅ **Log Sistemi**: Tüm işlemler loglanır
- ✅ **Profesyonel API Entegrasyonu**: Yahoo Finance, Twelve Data, Alpha Vantage desteği

## 📦 Kurulum

```bash
# Bağımlılıkları yükle
pip install -r requirements.txt

# Opsiyonel: Yahoo Finance için
pip install yfinance
```

## 🔧 Yapılandırma

`config.py` dosyasını düzenleyin:

```python
# Çalışma saati (TCMB güncellemesinden sonra)
EXECUTION_HOUR = 15
EXECUTION_MINUTE = 30

# Çıktı formatı
OUTPUT_FORMAT = "json"  # json, csv, veya her ikisi
```

### API Anahtarları (Opsiyonel)

Profesyonel API'ler için `.env` dosyası oluşturun:

```bash
CURRENCY_API_KEY=your_api_key_here
```

## 🎯 Kullanım

### Manuel Çalıştırma
```bash
python main.py
```

### Sadece Veri Çekme
```bash
python scraper.py
```

### Profesyonel Kaynaklar Demo
```bash
python professional_sources.py
```

## 📁 Dosya Yapısı

```
currency_tracker/
├── config.py              # Yapılandırma
├── scraper.py             # TCMB ve piyasa veri çekme
├── main.py                # Ana program + zamanlayıcı
├── professional_sources.py # Bloomberg, Yahoo Finance vb.
├── analyzer.py            # Veri analizi (geliştirme aşamasında)
├── requirements.txt       # Bağımlılıklar
├── currency_tracker.log   # Log dosyası
└── *.json, *.csv          # Çıktı dosyaları
```

## 📊 Örnek Çıktı

```
============================================================
📊 DÖVİZ KURU RAPORU
============================================================
Çekilme Zamanı: 2026-05-31 15:30:00
------------------------------------------------------------

💵 USD:
   TCMB Alış:     45.6312 TL
   TCMB Satış:    45.7134 TL
   Piyasa Alış:   45.6500 TL
   Piyasa Satış:  45.8000 TL
   Spread Farkı:  0.0866 TL
   TCMB Güncelleme: 31.05.2026

💵 EUR:
   TCMB Alış:     53.1224 TL
   TCMB Satış:    53.2181 TL
   Piyasa Alış:   53.1500 TL
   Piyasa Satış:  53.3200 TL
   Spread Farkı:  0.1019 TL
   TCMB Güncelleme: 31.05.2026
```

## 🔄 Cron ile Otomatik Çalıştırma (Linux/Mac)

```bash
# Crontab'ı aç
crontab -e

# Her iş günü 15:30'da çalıştır
30 15 * * 1-5 cd /workspace/currency_tracker && python main.py >> currency_tracker.log 2>&1
```

## 📈 Profesyonel API Entegrasyonları

| Kaynak | Ücret | API Key | Durum |
|--------|-------|---------|-------|
| TCMB XML | Ücretsiz | Gerekmez | ✅ Aktif |
| Yahoo Finance | Ücretsiz | Gerekmez | ✅ Hazır |
| Twelve Data | Freemium | Gerekir | ✅ Hazır |
| Alpha Vantage | Freemium | Gerekir | ✅ Hazır |
| Bloomberg Terminal | Ücretli | Gerekir | 🔜 Planlandı |

## 🛠️ Geliştirme

Yeni özellikler eklemek için:

1. `analyzer.py` - Veri analizi ve grafikler
2. `database.py` - SQLite/PostgreSQL entegrasyonu
3. `api_server.py` - REST API servisi
4. `dashboard.py` - Web dashboard (Streamlit/Dash)

## 📝 Notlar

- TCMB kurları iş günleri saat ~15:00'te güncellenir
- Hafta sonu ve resmi tatillerde önceki günün kurları kullanılır
- Piyasa verileri simüle edilmiştir, gerçek projelerde API kullanılmalıdır

## 📄 Lisans

MIT License
