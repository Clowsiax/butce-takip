"""
arayuz.py - Menü, kullanıcıdan güvenli girdi alma ve ekrana yazdırma.
"""

GELIR_KATEGORILERI = ["Maaş", "Burs", "Harçlık", "Diğer"]
GIDER_KATEGORILERI = ["Market", "Fatura", "Ulaşım", "Eğlence", "Diğer"]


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
