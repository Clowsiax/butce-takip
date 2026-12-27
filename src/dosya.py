"""
dosya.py - Bütçeyi JSON dosyasına kaydeder ve dosyadan yükler.
"""

import json

from src.butce import Butce
from src.islem import Islem


def kaydet(butce, dosya_yolu):
    """Limiti ve bütün işlemleri JSON dosyasına yazar."""
    islem_listesi = []
    for islem in butce.islemler:
        islem_listesi.append(islem.sozluge_cevir())
    veri = {"limit": butce.limit, "islemler": islem_listesi}
    with open(dosya_yolu, "w", encoding="utf-8") as dosya:
        json.dump(veri, dosya, ensure_ascii=False, indent=2)


def yukle(dosya_yolu):
    """JSON dosyasından bütçeyi okur."""
    with open(dosya_yolu, "r", encoding="utf-8") as dosya:
        veri = json.load(dosya)
    butce = Butce(veri["limit"])
    for kayit in veri["islemler"]:
        islem = Islem(kayit["tutar"], kayit["tur"],
                      kayit["kategori"], kayit["tarih"])
        butce.islem_ekle(islem)
    return butce
