"""
dosya.py - Bütçeyi JSON dosyasına kaydeder ve dosyadan yükler.
"""

import json

from src.butce import Butce
from src.islem import Islem


def kaydet(butce, dosya_yolu):
    """Limiti ve bütün işlemleri JSON dosyasına yazar.

    Yazma başarılıysa True, başarısızsa (ör. klasör yoksa) False döner.
    """
    islem_listesi = []
    for islem in butce.islemler:
        islem_listesi.append(islem.sozluge_cevir())
    veri = {"limit": butce.limit, "islemler": islem_listesi}
    try:
        with open(dosya_yolu, "w", encoding="utf-8") as dosya:
            json.dump(veri, dosya, ensure_ascii=False, indent=2)
        return True
    except OSError:
        return False


def yukle(dosya_yolu):
    """JSON dosyasından bütçeyi okur.

    Dosya yoksa ya da bozuksa program çökmesin diye boş bir bütçe
    döndürür.
    """
    try:
        with open(dosya_yolu, "r", encoding="utf-8") as dosya:
            veri = json.load(dosya)
    except FileNotFoundError:
        return Butce()
    except json.JSONDecodeError:
        print("Uyarı: Veri dosyası bozuk, boş bütçeyle başlanıyor.")
        return Butce()

    butce = Butce(veri["limit"])
    for kayit in veri["islemler"]:
        islem = Islem(kayit["tutar"], kayit["tur"],
                      kayit["kategori"], kayit["tarih"])
        butce.islem_ekle(islem)
    return butce
