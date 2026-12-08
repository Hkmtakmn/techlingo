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
    """Kayıtlı kullanıcıyı okur; dosya yoksa veya bozuksa yeni kullanıcı döndürür."""
    if not ILERLEME_DOSYASI.exists():
        return Kullanici()
    try:
        with ILERLEME_DOSYASI.open(encoding="utf-8") as dosya:
            return Kullanici.sozlukten(json.load(dosya))
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as hata:
        yedek = ILERLEME_DOSYASI.with_suffix(".bozuk.json")
        ILERLEME_DOSYASI.replace(yedek)
        print(f"Uyarı: İlerleme okunamadı ({hata}). Yedek: {yedek.name}")
        return Kullanici()

def kullanici_kaydet(kullanici: Kullanici) -> bool:
    """Kullanıcı verisini data/ilerleme.json dosyasına yazar."""
    try:
        VERI_KLASORU.mkdir(parents=True, exist_ok=True)
        ILERLEME_DOSYASI.write_text(
            json.dumps(asdict(kullanici), ensure_ascii=False, indent=2, default=list),
            encoding="utf-8",
        )
        return True
    except OSError as hata:
        print(f"Hata: İlerleme kaydedilemedi ({hata}).")
        return False

def rapor_yaz(kullanici: Kullanici, dersler: list[Ders]) -> Path | None:
    """İlerleme özetini okunabilir bir metin dosyasına yazar."""
    try:
        VERI_KLASORU.mkdir(parents=True, exist_ok=True)
        satirlar = [
            "TECHLINGO İLERLEME RAPORU", "=" * 40,
            f"Öğrenci : {kullanici.ad}",
            f"Tarih   : {datetime.now():%d.%m.%Y %H:%M}",
            f"XP      : {kullanici.xp}",
            f"Seviye  : {kullanici.seviye()}",
            f"Seri    : {kullanici.seri} gün",
            f"Doğruluk: {kullanici.dogru}/{kullanici.toplam}",
            "", "DERSLER",
        ]
        for ders in dersler:
            sonuc = kullanici.tamamlanan.get(ders.id) or {}
            durum = f"{sonuc.get('yildiz', 0)} yıldız, %{sonuc.get('oran', 0)}"
            satirlar.append(f"- {ders.ad}: {durum if sonuc else 'tamamlanmadı'}")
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
