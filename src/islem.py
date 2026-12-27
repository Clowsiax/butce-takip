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

    def satir_metni(self):
        """İşlemi listede gösterilecek tek satırlık metne çevirir."""
        if self.tur == GELIR:
            isaret = "+"
        else:
            isaret = "-"
        return f"{self.tarih}  {self.kategori:<10} {isaret}{self.tutar:.2f} TL"

    def sozluge_cevir(self):
        """İşlemi JSON dosyasına yazılabilecek bir sözlüğe çevirir."""
        return {
            "tutar": self.tutar,
            "tur": self.tur,
            "kategori": self.kategori,
            "tarih": self.tarih,
        }
