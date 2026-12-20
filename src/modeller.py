"""TechLingo veri modelleri: kelime, soru, ders ve kullanıcı sınıfları."""
from dataclasses import dataclass, field, fields
from datetime import date


@dataclass
class Kelime:
    """İngilizce terimi, Türkçe karşılığını ve örnek cümlesini tutar."""

    en: str
    tr: str
    ornek: str = ""


@dataclass
class Soru:
    """Bir soruyu, seçeneklerini ve cevap kontrolünü temsil eder."""

    tip: str
    metin: str
    cevap: str
    secenekler: list[str] = field(default_factory=list)
    aciklama: str = ""
    ipucu: str = ""

    def kontrol(self, girdi: str) -> bool:
        """Cevabı harf büyüklüğü ve boşluk farkı olmadan karşılaştırır."""
        duzenli_girdi = " ".join(girdi.lower().split())
        duzenli_cevap = " ".join(self.cevap.lower().split())
        return duzenli_girdi == duzenli_cevap


@dataclass
class Ders:
    """Bir üniteyi kelimeleri ve sorularıyla birlikte tutar."""

    id: str
    ad: str
    aciklama: str
    kelimeler: list[Kelime]
    sorular: list[Soru]


@dataclass
class Kullanici:
    """Öğrencinin ilerlemesini ve oyunlaştırma verilerini tutar."""

    ad: str = "Öğrenci"
    xp: int = 0
    seri: int = 0
    son_tarih: str = ""
    tamamlanan: dict[str, dict] = field(default_factory=dict)
    ogrenilen: set[str] = field(default_factory=set)
    dogru: int = 0
    toplam: int = 0

    def seviye(self) -> int:
        """Her 150 XP'de bir seviye artırır."""
        return self.xp // 150 + 1

    def xp_ekle(self, miktar: int) -> None:
        """Negatif değerleri yok sayarak XP ekler."""
        self.xp += max(0, int(miktar))

    def seri_guncelle(self) -> None:
        """Günlük çalışma serisini son çalışma tarihine göre günceller."""
        bugun = date.today()
        try:
            if self.son_tarih:
                once = date.fromisoformat(self.son_tarih)
                fark = (bugun - once).days
            else:
                fark = 1
        except ValueError:
            fark = 99
        if fark == 1 and self.son_tarih:
            self.seri += 1
        elif fark != 0:
            self.seri = 1
        self.son_tarih = bugun.isoformat()

    def ders_tamamla(self, ders: Ders, dogru: int, toplam: int) -> dict:
        """Sonucu kaydeder, kelimeleri öğretir ve günlük seriyi günceller."""
        oran = round(100 * dogru / toplam) if toplam else 0
        if oran == 100:
            yildiz = 3
        elif oran >= 70:
            yildiz = 2
        else:
            yildiz = 1
        eski = self.tamamlanan.get(ders.id, {})
        self.tamamlanan[ders.id] = {
            "yildiz": max(yildiz, int(eski.get("yildiz", 0))),
            "oran": max(oran, int(eski.get("oran", 0))),
            "deneme": int(eski.get("deneme", 0)) + 1,
        }
        self.ogrenilen.update(kelime.en for kelime in ders.kelimeler)
        self.dogru += dogru
        self.toplam += toplam
        self.seri_guncelle()
        return self.tamamlanan[ders.id]

    @classmethod
    def sozlukten(cls, veri: dict) -> "Kullanici":
        """JSON sözlüğünden güvenli bir kullanıcı üretir."""
        alanlar = {alan.name for alan in fields(cls)}
        temiz = {anahtar: deger for anahtar, deger in veri.items()
                 if anahtar in alanlar}
        for alan in ("xp", "seri", "dogru", "toplam"):
            temiz[alan] = int(temiz.get(alan, 0))
        temiz["ogrenilen"] = set(temiz.get("ogrenilen", []))
        for sonuc in temiz.get("tamamlanan", {}).values():
            for alan in ("yildiz", "oran", "deneme"):
                sonuc[alan] = int(sonuc.get(alan, 0))
        return cls(**temiz)
