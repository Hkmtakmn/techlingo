"""Ders içeriğini JSON dosyasından okur ve sözlük araması yapar."""
import json
from pathlib import Path

from .modeller import Ders, Kelime, Soru

DERS_DOSYASI = Path(__file__).resolve().parent.parent / "data" / "dersler.json"


def dersleri_yukle() -> list[Ders]:
    """data/dersler.json dosyasını okuyup Ders nesneleri üretir."""
    try:
        with DERS_DOSYASI.open(encoding="utf-8") as dosya:
            veri = json.load(dosya)
        return [_ders_olustur(kayit) for kayit in veri["dersler"]]
    except (OSError, ValueError, KeyError, TypeError) as hata:
        print(f"Hata: Ders içeriği yüklenemedi ({hata}).")
        return []


def _ders_olustur(kayit: dict) -> Ders:
    """Tek bir ders kaydını Kelime ve Soru nesnelerine dönüştürür."""
    kelimeler = [
        Kelime(k["en"], k["tr"], k.get("ornek", ""))
        for k in kayit["kelimeler"]
    ]
    sorular = [
        Soru(
            s["tip"],
            s["metin"],
            s["cevap"],
            s.get("secenekler", []),
            s.get("aciklama", ""),
            s.get("ipucu", ""),
        )
        for s in kayit["sorular"]
    ]
    return Ders(
        kayit["id"], kayit["ad"], kayit["aciklama"], kelimeler, sorular
    )


def kelime_ara(dersler: list[Ders], sorgu: str) -> list[tuple[Kelime, str]]:
    """İngilizce veya Türkçe metne göre arar; terimi ders adıyla döndürür."""
    sorgu = sorgu.lower().strip()
    return [
        (kelime, ders.ad)
        for ders in dersler
        for kelime in ders.kelimeler
        if not sorgu
        or sorgu in kelime.en.lower()
        or sorgu in kelime.tr.lower()
    ]
