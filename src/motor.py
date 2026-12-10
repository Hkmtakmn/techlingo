"""Ders oturumunu yürüten soru-cevap motoru."""
import random

from . import arayuz
from .modeller import Ders, Kullanici

DOGRU_XP, BITIRME_XP, MUKEMMEL_XP = 10, 25, 10

def ders_calistir(ders: Ders, kullanici: Kullanici) -> None:
    """Soruları karıştırarak dersi oynatır, XP'yi ve sonucu kaydeder."""
    sorular = ders.sorular[:]
    random.shuffle(sorular)
    arayuz.ders_basligi(ders)
    dogru = 0
    for sira, soru in enumerate(sorular, start=1):
        arayuz.soru_basligi(sira, len(sorular))
        if soru.kontrol(arayuz.soru_sor(soru)):
            dogru += 1
            kullanici.xp_ekle(DOGRU_XP)
            arayuz.geri_bildirim(soru, True, DOGRU_XP)
        else:
            arayuz.geri_bildirim(soru, False, 0)
        arayuz.devam()
    bonus = BITIRME_XP + (MUKEMMEL_XP if dogru == len(sorular) else 0)
    kullanici.xp_ekle(bonus)
    sonuc = kullanici.ders_tamamla(ders, dogru, len(sorular))
    arayuz.sonuc_ekrani(ders, dogru, len(sorular), dogru * DOGRU_XP + bonus, sonuc["yildiz"])
