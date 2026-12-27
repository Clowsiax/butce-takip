# Bütçe Takip

Gelir ve giderlerinizi kaydeden, kategorilere göre rapor çıkaran ve harcama limitine yaklaşınca uyaran konsol programı.

![Rapor ekranı](docs/ekran_rapor.png)

## Problem

Öğrenciler ve çalışanlar ay içinde paranın nereye gittiğini çoğu zaman takip edemez. Defter ya da not uygulamasıyla tutulan kayıtlarda toplamı, kategorilere dağılımı ve limitin ne kadarının kullanıldığını görmek için elle hesap yapmak gerekir.

## Çözüm

- Gelir ve gider kayıtları kategoriyle birlikte girilir ve **JSON dosyasına kaydedilir**; program kapansa da kayıtlar kaybolmaz.
- **Rapor** ekranı toplam geliri, gideri, bakiyeyi ve her kategorinin payını yüzde ve çubuk grafikle gösterir.
- Kullanıcı bir **harcama limiti** belirler; harcama limitin %80'ine ulaşınca uyarı, aşınca dikkat mesajı verilir.
- Hatalı girdilerde (harf, negatif sayı, olmayan menü seçeneği) program **çökmez**, yeniden sorar.

## Kurulum ve çalıştırma

Python 3.10 veya üstü yeterlidir; harici kütüphane gerekmez.

```bash
git clone https://github.com/Clowsiax/butce-takip.git
cd butce-takip
python main.py
```

## Kullanım

```
===== BÜTÇE TAKİP =====
1. Gelir ekle
2. Gider ekle
3. İşlemleri listele
4. İşlem sil
5. Rapor
6. Harcama limiti belirle
0. Çıkış
```

![Gider ekleme ve limit uyarısı](docs/ekran_gider.png)

## Proje yapısı

```
butce-takip/
├── main.py           # başlangıç noktası: menü döngüsü
├── src/
│   ├── islem.py      # Islem sınıfı: tek bir gelir/gider kaydı
│   ├── butce.py      # Butce sınıfı: işlem listesi, toplamlar, oranlar
│   ├── dosya.py      # JSON dosyasına kaydetme ve yükleme
│   └── arayuz.py     # menü, güvenli girdi alma, ekrana yazdırma
├── data/butce.json   # örnek veri
└── docs/             # rapor, sunum ve ekran görüntüleri
```

## Ekip ve görevler

| Üye | Sorumlu olduğu bölüm | Kullanılan yapılar |
|---|---|---|
| Batuhan Akıncı (255815031) | Bütün modüller: `main.py`, `islem.py`, `butce.py`, `dosya.py`, `arayuz.py` | Sınıflar, liste ve sözlük, döngüler, `json` modülü, `try/except` ile hata yönetimi |

Tek kişilik projedir. Geliştirme sırasında yapay zekâ aracı (Claude) kod yazımında ve açıklamalarda yardımcı olarak kullanılmıştır.

Programlama 1 dersi dönem projesi · Kastamonu Üniversitesi Tosya MYO, Yapay Zekâ Operatörlüğü
