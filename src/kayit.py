"""İlerleme dosyası, metin raporu ve sıfırlama işlemlerini yönetir."""
import json
from dataclasses import asdict
from datetime import datetime
from pathlib import Path

from .modeller import Ders, Kullanici

VERI_KLASORU = Path(__file__).resolve().parent.parent / "data"
ILERLEME_DOSYASI = VERI_KLASORU / "ilerleme.json"
RAPOR_DOSYASI = VERI_KLASORU / "ilerleme_raporu.txt"


def kullanici_yukle() -> Kullanici:
    """Kayıtlı kullanıcıyı okur; dosya yoksa veya bozuksa yenisini döndürür."""
    if not ILERLEME_DOSYASI.exists():
        return Kullanici()
    try:
        with ILERLEME_DOSYASI.open(encoding="utf-8") as dosya:
            return Kullanici.sozlukten(json.load(dosya))
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as hata:
        yedek = ILERLEME_DOSYASI.with_suffix(".bozuk.json")
        try:
            ILERLEME_DOSYASI.replace(yedek)
            yedek_bilgisi = f"Yedek: {yedek.name}"
        except OSError:
            yedek_bilgisi = "Dosya yedeklenemedi."
        print(f"Uyarı: İlerleme okunamadı ({hata}). {yedek_bilgisi}")
        return Kullanici()


def kullanici_kaydet(kullanici: Kullanici) -> bool:
    """Kullanıcı verisini data/ilerleme.json dosyasına yazar."""
    try:
        VERI_KLASORU.mkdir(parents=True, exist_ok=True)
        metin = json.dumps(
            asdict(kullanici),
            ensure_ascii=False,
            indent=2,
            default=list,
        )
        ILERLEME_DOSYASI.write_text(metin, encoding="utf-8")
        return True
    except OSError as hata:
        print(f"Hata: İlerleme kaydedilemedi ({hata}).")
        return False


def rapor_yaz(kullanici: Kullanici, dersler: list[Ders]) -> Path | None:
    """İlerleme özetini okunabilir bir metin dosyasına yazar."""
    try:
        VERI_KLASORU.mkdir(parents=True, exist_ok=True)
        tarih = f"{datetime.now():%d.%m.%Y %H:%M}"
        satirlar = [
            "TECHLINGO İLERLEME RAPORU",
            "=" * 40,
            f"Öğrenci : {kullanici.ad}",
            f"Tarih   : {tarih}",
            f"XP      : {kullanici.xp}",
            f"Seviye  : {kullanici.seviye()}",
            f"Seri    : {kullanici.seri} gün",
            f"Doğruluk: {kullanici.dogru}/{kullanici.toplam}",
            "",
            "DERSLER",
        ]
        for ders in dersler:
            sonuc = kullanici.tamamlanan.get(ders.id) or {}
            if sonuc:
                yildiz = sonuc.get("yildiz", 0)
                oran = sonuc.get("oran", 0)
                durum = f"{yildiz} yıldız, %{oran}"
            else:
                durum = "tamamlanmadı"
            satirlar.append(f"- {ders.ad}: {durum}")
        RAPOR_DOSYASI.write_text("\n".join(satirlar) + "\n", encoding="utf-8")
        return RAPOR_DOSYASI
    except OSError as hata:
        print(f"Hata: Rapor oluşturulamadı ({hata}).")
        return None


def ilerlemeyi_sifirla() -> bool:
    """Kayıtlı ilerleme dosyasını siler."""
    try:
        ILERLEME_DOSYASI.unlink(missing_ok=True)
        return True
    except OSError as hata:
        print(f"Hata: İlerleme sıfırlanamadı ({hata}).")
        return False
