"""
butce.py - Bütün işlemleri ve harcama limitini tutan Butce sınıfı.
"""

from src.islem import GELIR, GIDER


class Butce:
    """İşlem listesini yönetir; toplamları ve oranları hesaplar."""

    def __init__(self, limit=0):
        self.islemler = []
        self.limit = limit

    def islem_ekle(self, islem):
        """Listeye yeni bir işlem ekler."""
        self.islemler.append(islem)

    def islem_sil(self, sira):
        """Verilen sıradaki işlemi siler.

        Kullanıcı 1'den saymaya başlar, liste 0'dan başlar; bu yüzden 1
        çıkarılır.
        """
        self.islemler.pop(sira - 1)

    def toplam(self, tur):
        """Verilen türdeki (gelir ya da gider) işlemlerin toplamını bulur."""
        toplam = 0
        for islem in self.islemler:
            if islem.tur == tur:
                toplam += islem.tutar
        return toplam

    def bakiye(self):
        """Toplam gelirden toplam gideri çıkarır."""
        return self.toplam(GELIR) - self.toplam(GIDER)

    def kategori_giderleri(self):
        """Her kategoride ne kadar harcandığını sözlük olarak döndürür.

        Örnek sonuç: {"Market": 1250.0, "Ulaşım": 300.0}
        """
        giderler = {}
        for islem in self.islemler:
            if islem.tur == GIDER:
                onceki = giderler.get(islem.kategori, 0)
                giderler[islem.kategori] = onceki + islem.tutar
        return giderler

    def limit_kullanim_orani(self):
        """Harcanan paranın limite oranını yüzde olarak döndürür.

        Limit belirlenmemişse (0) bölme yapılamaz, bu yüzden None döner.
        """
        if self.limit <= 0:
            return None
        return self.toplam(GIDER) / self.limit * 100
