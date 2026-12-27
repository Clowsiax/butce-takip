"""
arayuz.py - Menü, kullanıcıdan güvenli girdi alma ve ekrana yazdırma.
"""

from src.islem import GELIR, GIDER

GELIR_KATEGORILERI = ["Maaş", "Burs", "Harçlık", "Diğer"]
GIDER_KATEGORILERI = ["Market", "Fatura", "Ulaşım", "Eğlence", "Diğer"]
CUBUK_UZUNLUGU = 20   # rapordaki çubuk grafiğin en uzun hali (karakter)
UYARI_ORANI = 80      # limitin yüzde kaçında uyarı verilecek


def menu_goster():
    """Ana menüyü ekrana yazar."""
    print("\n===== BÜTÇE TAKİP =====")
    print("1. Gelir ekle")
    print("2. Gider ekle")
    print("3. İşlemleri listele")
    print("4. İşlem sil")
    print("5. Rapor")
    print("6. Harcama limiti belirle")
    print("0. Çıkış")


def sayi_al(mesaj):
    """Kullanıcıdan sıfırdan büyük bir sayı alır.

    Harf ya da negatif sayı girilirse program çökmez, yeniden sorar.
    Türkçe klavyede virgül kullanıldığı için virgül noktaya çevrilir.
    """
    while True:
        metin = input(mesaj).replace(",", ".")
        try:
            sayi = float(metin)
            if sayi > 0:
                return sayi
            print("Sayı sıfırdan büyük olmalı.")
        except ValueError:
            print("Lütfen geçerli bir sayı girin.")


def numara_al(mesaj, en_buyuk):
    """1 ile en_buyuk arasında tam sayı alır; hatalıysa yeniden sorar."""
    while True:
        try:
            numara = int(input(mesaj))
            if 1 <= numara <= en_buyuk:
                return numara
            print(f"1 ile {en_buyuk} arasında bir sayı girin.")
        except ValueError:
            print("Lütfen bir sayı girin.")


def kategori_sec(kategoriler):
    """Kategorileri numaralı listeler, seçilen kategorinin adını döndürür."""
    for sira, kategori in enumerate(kategoriler, start=1):
        print(f"  {sira}. {kategori}")
    secim = numara_al("Kategori numarası: ", len(kategoriler))
    return kategoriler[secim - 1]


def islemleri_goster(islemler):
    """İşlemleri numaralı bir liste halinde ekrana yazar."""
    if not islemler:
        print("Henüz kayıtlı işlem yok.")
        return
    for sira, islem in enumerate(islemler, start=1):
        print(f"{sira:>3}. {islem.satir_metni()}")


def rapor_goster(butce):
    """Toplamları, kategori dağılımını ve limit durumunu yazar."""
    toplam_gider = butce.toplam(GIDER)
    print(f"\nToplam gelir : {butce.toplam(GELIR):10.2f} TL")
    print(f"Toplam gider : {toplam_gider:10.2f} TL")
    print(f"Bakiye       : {butce.bakiye():10.2f} TL")
    print("\nKategorilere göre giderler:")
    for kategori, tutar in butce.kategori_giderleri().items():
        yuzde = tutar / toplam_gider * 100
        cubuk = "#" * round(yuzde / 100 * CUBUK_UZUNLUGU)
        print(f"  {kategori:<10} {tutar:9.2f} TL  %{yuzde:5.1f}  {cubuk}")
    limit_durumu_goster(butce)


def limit_durumu_goster(butce):
    """Harcama limitinin ne kadarının kullanıldığını söyler."""
    oran = butce.limit_kullanim_orani()
    if oran is None:
        print("\nHarcama limiti belirlenmedi (menüde 6).")
    elif oran >= 100:
        print(f"\nDİKKAT: Harcama limitini aştınız! (%{oran:.0f})")
    elif oran >= UYARI_ORANI:
        print(f"\nUyarı: Harcama limitine yaklaştınız. (%{oran:.0f})")
    else:
        print(f"\nHarcama limiti kullanımı: %{oran:.0f}")
