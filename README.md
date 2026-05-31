# Döviz Kuru Takip ve Analiz Sistemi

Bu proje, Türkiye Cumhuriyet Merkez Bankası (TCMB) resmi verilerini ve piyasa kaynaklı efektif döviz kurlarını otomatik olarak çeken, analiz eden ve raporlayan profesyonel bir Python tabanlı sistemdir. Sistem, USD, EUR ve GBP gibi temel para birimlerinin alış-satış makaslarını (spread) hesaplar, veri güncelliğini kontrol eder ve geçmiş verileri JSON formatında arşivler.

## Özellikler

- Çoklu Veri Kaynağı: TCMB XML API üzerinden resmi kurlar çekilir. Ek olarak piyasa verileri için yapılandırılabilir kaynaklar desteklenir.
- Otomatik Tarih Kontrolü: TCMB verilerinin son güncelleme tarihi kontrol edilir. Veri belirli bir günden eskiyse kullanıcı uyarılır.
- Spread Analizi: Alış ve satış kurları arasındaki fark ve yüzde oranı otomatik hesaplanır.
- Zamanlanmış Çalışma: Sistem, TCMB'nin günlük kurları yayınladığı saat (genellikle 15:00) dikkate alınarak, her iş günü 15:30'da otomatik çalışacak şekilde cron ile yapılandırılabilir.
- Veri Arşivleme: Çekilen veriler tarih damgası ile birlikte JSON formatında kaydedilir.
- Modüler Yapı: Proje; veri çekme (scraper), analiz (analyzer), yapılandırma (config) ve ana çalışma (main) modülleri olarak ayrılmıştır. Bu sayede geliştirilmesi ve bakımı kolaydır.

## Gereksinimler

Projenin çalışması için aşağıdaki gereksinimlerin sağlanması gerekir:

- Python 3.8 veya üzeri
- requests kütüphanesi
- pandas kütüphanesi (veri analizi için)
- lxml kütüphanesi (XML işleme için)

Gerekli kütüphaneleri yüklemek için:

pip install -r requirements.txt

## Kurulum ve Kullanım

1. Depoyu Klonlayın

Terminalinizi açın ve projeyi bilgisayarınıza indirin:

git clone https://github.com/aslikoca6396/heyarea.git
cd heyarea

2. Yapılandırma

config.py dosyası üzerinden izlenecek para birimleri, eşik değerleri ve veri kaynakları ayarlanabilir. Varsayılan ayarlar USD, EUR ve GBP için tanımlanmıştır.

3. Manuel Çalıştırma

Sistemi manuel olarak test etmek veya anlık veri çekmek için:

python currency_tracker/main.py

Çıktı olarak terminalde güncel kurlar, spread oranları ve veri tarihi görüntülenir. Veriler proje dizininde fx_rates.json dosyasına kaydedilir.

4. Otomatik Çalıştırma (Cron)

Sistemin her iş günü saat 15:30'da otomatik çalışması için Linux/macOS üzerinde cron job tanımlanmalıdır.

crontab -e

Açılan editöre aşağıdaki satırı ekleyin (proje yolunu kendi bilgisayarınızdaki mutlak yol ile güncelleyin):

30 15 * * 1-5 cd /path/to/heyarea && /usr/bin/python3 currency_tracker/main.py >> /path/to/heyarea/cron_log.txt 2>&1

Bu ayar, sistemin Pazartesi'den Cumaya kadar her gün 15:30'da çalışmasını ve çıktıları cron_log.txt dosyasına kaydetmesini sağlar.

## Proje Yapısı

heyarea/
├── currency_tracker/
│   ├── main.py              # Uygulamanın giriş noktası
│   ├── config.py            # Ayarlar ve sabitler
│   ├── scraper.py           # TCMB ve diğer kaynaklardan veri çekme
│   ├── analyzer.py          # Spread hesaplama ve veri analizi
│   └── professional_sources.py # Piyasa verileri için genişletilebilir yapı
├── requirements.txt         # Python bağımlılıkları
├── README.md                # Bu dosya
└── .gitignore               # Git tarafından yoksayılacak dosyalar

## Veri Kaynakları

- TCMB (Türkiye Cumhuriyet Merkez Bankası): Resmi günlük döviz kurları (XML).
- Piyasa Verileri: Genişletilebilir modül yapısı sayesinde farklı finansal API'ler entegre edilebilir.

## Notlar

- TCMB, hafta sonu ve resmi tatillerde kur güncellemesi yapmaz. Sistem bu durumları tespit ederek kullanıcıyı bilgilendirir.
- Büyük ölçekli kullanım için profesyonel veri sağlayıcılarından (Bloomberg, Reuters, Twelve Data vb.) API anahtarı alınarak professional_sources.py modülü genişletilmelidir.

## Lisans

Bu proje açık kaynak kodludur ve MIT lisansı altında dağıtılmaktadır.

## İletişim

Sorularınız ve önerileriniz için GitHub üzerinden iletişim kurabilirsiniz.
