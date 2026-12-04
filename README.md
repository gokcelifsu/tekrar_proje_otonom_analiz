# Otonom Araç Sensör Verisi Analizi

Python, **NumPy** ve **Pandas** kullanılarak otonom araç sensör verilerinin analiz edildiği tekrar uygulaması.

## Özellikler
* **Pandas** ile CSV dosyasından zaman, hız ve engel mesafesi verilerini okuma
* **NumPy** ile ortalama hız, ortalama engel mesafesi ve en yakın engel mesafesini hesaplama
* Fonksiyon ve sınıf (`class`) yapısıyla modüler kod tasarımı

## Proje Dosyaları
* `proje_tekrar.py` : Sensör verilerini oluşturan ve analiz eden Python kodu
* `sensor_verileri.csv`: Zaman (`zaman_sn`), hız (`hiz_kmh`) ve engel mesafesi (`engel_mesafesi_m`) verileri

## Kurulum ve Çalıştırma
```bash
pip install numpy pandas
python proje_tekrar.py
