"""
islem.py - Tek bir gelir ya da gider kaydını tutan Islem sınıfı.
"""

GELIR = "gelir"
GIDER = "gider"


class Islem:
    """Bir para hareketi: tutar, tür (gelir/gider), kategori ve tarih."""

    def __init__(self, tutar, tur, kategori, tarih):
        self.tutar = tutar
        self.tur = tur
        self.kategori = kategori
        self.tarih = tarih
