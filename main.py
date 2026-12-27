"""
main.py - Bütçe Takip programının başlangıç noktası.

Menüden gelen seçime göre ilgili modüldeki fonksiyonu çağırır.
"""

import os
from datetime import date

from src import arayuz, dosya
from src.islem import GELIR, GIDER, Islem

# Veri dosyasının yeri main.py'nin bulunduğu klasöre göre bulunur;
# böylece program hangi klasörden çalıştırılırsa çalıştırılsın aynı
# dosyayı kullanır.
PROJE_KLASORU = os.path.dirname(os.path.abspath(__file__))
VERI_DOSYASI = os.path.join(PROJE_KLASORU, "data", "butce.json")


def islem_ekle(butce, tur):
    """Kullanıcıdan tutar ve kategori alıp yeni bir işlem ekler."""
    if tur == GELIR:
        kategoriler = arayuz.GELIR_KATEGORILERI
    else:
        kategoriler = arayuz.GIDER_KATEGORILERI
    tutar = arayuz.sayi_al("Tutar (TL): ")
    kategori = arayuz.kategori_sec(kategoriler)
    tarih = date.today().strftime("%d.%m.%Y")
    butce.islem_ekle(Islem(tutar, tur, kategori, tarih))
    print("İşlem eklendi.")
    if tur == GIDER:
        arayuz.limit_durumu_goster(butce)


def islem_sil(butce):
    """İşlemleri listeler ve kullanıcının seçtiği işlemi siler."""
    if not butce.islemler:
        print("Silinecek işlem yok.")
        return
    arayuz.islemleri_goster(butce.islemler)
    sira = arayuz.numara_al("Silinecek işlem numarası: ",
                            len(butce.islemler))
    butce.islem_sil(sira)
    print("İşlem silindi.")


def verileri_kaydet(butce):
    """Bütçeyi dosyaya yazar; yazılamazsa kullanıcıyı uyarır."""
    if not dosya.kaydet(butce, VERI_DOSYASI):
        print("Uyarı: Veriler dosyaya kaydedilemedi!")


def main():
    """Menüyü gösterir ve kullanıcı çıkana kadar seçimleri uygular."""
    butce = dosya.yukle(VERI_DOSYASI)
    while True:
        arayuz.menu_goster()
        secim = input("Seçiminiz: ").strip()
        if secim == "1":
            islem_ekle(butce, GELIR)
        elif secim == "2":
            islem_ekle(butce, GIDER)
        elif secim == "3":
            arayuz.islemleri_goster(butce.islemler)
        elif secim == "4":
            islem_sil(butce)
        elif secim == "5":
            arayuz.rapor_goster(butce)
        elif secim == "6":
            butce.limit = arayuz.sayi_al("Yeni harcama limiti (TL): ")
        elif secim == "0":
            print("Güle güle!")
            break
        else:
            print("Geçersiz seçim, 0-6 arası bir sayı girin.")
        # Her adımdan sonra kaydedilir; program aniden kapansa bile
        # girilen veriler kaybolmaz.
        verileri_kaydet(butce)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C'ye basılınca hata mesajı yerine düzgün bir çıkış yapılır.
        print("\nProgram kapatıldı.")
