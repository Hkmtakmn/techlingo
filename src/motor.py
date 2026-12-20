"""Ders oturumunun soru sırası, cevap kontrolü ve puanlamasını yönetir."""
import random

from .modeller import Ders, Kullanici, Soru

DOGRU_XP, BITIRME_XP, MUKEMMEL_XP = 10, 25, 10


class Oturum:
    """Bir dersin karıştırılmış sorularını ve anlık puanını yönetir."""

    def __init__(self, ders: Ders, kullanici: Kullanici) -> None:
        """Soruları karıştırır ve sayaçları sıfırlar."""
        self.ders = ders
        self.kullanici = kullanici
        self.sorular = random.sample(ders.sorular, len(ders.sorular))
        self.sira = 0
        self.dogru = 0
        self.kazanilan = 0
        self.sonuc: dict = {}

    def guncel(self) -> Soru:
        """Sıradaki soruyu döndürür."""
        return self.sorular[self.sira]

    def secenekler(self) -> list[str]:
        """Güncel sorunun seçeneklerini karıştırılmış olarak döndürür."""
        secenekler = self.guncel().secenekler[:]
        random.shuffle(secenekler)
        return secenekler

    def cevapla(self, cevap: str) -> bool:
        """Cevabı kontrol eder; doğruysa XP ekler ve sonucu döndürür."""
        if self.guncel().kontrol(cevap):
            self.dogru += 1
            self.kullanici.xp_ekle(DOGRU_XP)
            self.kazanilan += DOGRU_XP
            return True
        return False

    def ilerle(self) -> bool:
        """Sonraki soruya geçer; ders bittiyse bonusu ekleyip kaydeder."""
        self.sira += 1
        if self.sira < len(self.sorular):
            return False
        bonus = BITIRME_XP
        if self.dogru == len(self.sorular):
            bonus += MUKEMMEL_XP
        self.kullanici.xp_ekle(bonus)
        self.kazanilan += bonus
        self.sonuc = self.kullanici.ders_tamamla(
            self.ders, self.dogru, len(self.sorular)
        )
        return True
