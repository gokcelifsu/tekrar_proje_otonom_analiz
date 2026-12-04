import numpy as np
import pandas as pd


def veri_dosyasi_hazirla(dosya_adi="sensor_verileri.csv"):
    """CSV yoksa örnek otonom araç sensör verisi oluşturur."""
    veri = [
        {"zaman_sn": 0.0, "hiz_kmh": 40.0, "engel_mesafesi_m": 62.5},
        {"zaman_sn": 0.5, "hiz_kmh": 42.0, "engel_mesafesi_m": 48.0},
        {"zaman_sn": 1.0, "hiz_kmh": 38.5, "engel_mesafesi_m": 24.3},
        {"zaman_sn": 1.5, "hiz_kmh": 31.0, "engel_mesafesi_m": 11.8},
        {"zaman_sn": 2.0, "hiz_kmh": 22.0, "engel_mesafesi_m": 5.4},
        {"zaman_sn": 2.5, "hiz_kmh": 14.5, "engel_mesafesi_m": 3.2},
        {"zaman_sn": 3.0, "hiz_kmh": 18.0, "engel_mesafesi_m": 9.6},
        {"zaman_sn": 3.5, "hiz_kmh": 27.5, "engel_mesafesi_m": 19.4},
    ]
    df = pd.DataFrame(veri)
    df.to_csv(dosya_adi, index=False)


class OtonomAracAnaliz:
    """Pandas ve NumPy ile sensör verilerini analiz eden sınıf."""

    def __init__(self, csv_adi="sensor_verileri.csv"):
        self.df = pd.read_csv(csv_adi)

    def analiz_et(self):
        hiz = self.df["hiz_kmh"].to_numpy()
        mesafe = self.df["engel_mesafesi_m"].to_numpy()

        ortalama_hiz = np.mean(hiz)
        ortalama_mesafe = np.mean(mesafe)
        en_yakin_indeks = np.argmin(mesafe)
        en_yakin_mesafe = mesafe[en_yakin_indeks]

        return ortalama_hiz, ortalama_mesafe, en_yakin_mesafe


def main():
    dosya = "sensor_verileri.csv"
    veri_dosyasi_hazirla(dosya)

    analiz = OtonomAracAnaliz(dosya)
    ort_hiz, ort_mesafe, en_yakin = analiz.analiz_et()

    print(f"Ortalama Hız: {ort_hiz:.2f} km/s")
    print(f"Ortalama Engel Mesafesi: {ort_mesafe:.2f} m")
    print(f"En Yakın Engel: {en_yakin:.2f} m")


if __name__ == "__main__":
    main()