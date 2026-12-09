"""Konsol arayüzü: menüler, sorular, geri bildirim ve ekranlar."""
import os
import random
import sys

from .icerik import kelime_ara
from .modeller import Ders, Kullanici, Soru

RENKLER = {
    "kirmizi": "\033[91m", "yesil": "\033[92m", "sari": "\033[93m",
    "mavi": "\033[94m", "mor": "\033[95m", "gri": "\033[90m", "kalin": "\033[1m",
}
SIFIRLA = "\033[0m"
RENK_AKTIF = sys.stdout.isatty()
if os.name == "nt" and RENK_AKTIF:
    os.system("")

def yaz(metin: str = "", renk: str = "") -> None:
    """Metni, renk desteği varsa ANSI rengiyle yazdırır."""
    if RENK_AKTIF and renk in RENKLER:
        print(f"{RENKLER[renk]}{metin}{SIFIRLA}")
    else:
        print(metin)

def metin_al(soru: str, varsayilan: str = "") -> str:
    """Boş olmayan bir metin alır; girdi akışı biterse varsayılanı döndürür."""
    etiket = f"{soru} [{varsayilan}]" if varsayilan else soru
    while True:
        try:
            ham = input(f"{etiket}: ").strip()
        except EOFError:
            if varsayilan:
                return varsayilan
            raise SystemExit("\nGirdi akışı sona erdi.")
        if ham or varsayilan:
            return ham or varsayilan
        yaz("Bu alan boş bırakılamaz.", "kirmizi")

def secim_al(soru: str, alt: int, ust: int) -> int:
    """Belirtilen aralıkta geçerli bir tam sayı alır."""
    while True:
        ham = metin_al(soru)
        if ham.isdigit() and alt <= int(ham) <= ust:
            return int(ham)
        yaz(f"Geçersiz seçim. {alt}-{ust} arasında bir sayı girin.", "kirmizi")

def onay_al(soru: str) -> bool:
    """Evet için E, hayır için H cevabı alır."""
    while True:
        cevap = metin_al(f"{soru} (E/H)").lower()
        if cevap in ("e", "evet", "h", "hayır", "hayir"):
            return cevap in ("e", "evet")
        yaz("Lütfen E veya H yazın.", "kirmizi")

def devam() -> None:
    """Kullanıcı Enter'a basana kadar bekler."""
    try:
        input("\nDevam etmek için Enter...")
    except EOFError:
        pass

def cubuk(oran: float, genislik: int = 22) -> str:
    """Yüzde değerini metin tabanlı bir çubuk olarak döndürür."""
    dolu = round(genislik * max(0, min(100, oran)) / 100)
    return "█" * dolu + "░" * (genislik - dolu)

def karsilama(kullanici: Kullanici, dersler: list[Ders]) -> None:
    """Ana ekranı, profil özetini ve menüyü gösterir."""
    terim = sum(len(ders.kelimeler) for ders in dersler)
    yaz()
    yaz("=" * 60, "mor")
    yaz("  TECHLINGO  ·  Yapay Zeka İçin Teknik İngilizce", "kalin")
    yaz("=" * 60, "mor")
    yaz(f"  {kullanici.ad} | Seviye {kullanici.seviye()} | {kullanici.xp} XP | Seri: {kullanici.seri} gün")
    yaz(f"  Ders: {len(kullanici.tamamlanan)}/{len(dersler)} | Terim: {len(kullanici.ogrenilen)}/{terim}", "gri")
    yaz("-" * 60, "gri")
    yaz("  1) Dersler        2) Sözlük       3) İstatistikler")
    yaz("  4) Rapor oluştur  5) Sıfırla      0) Çıkış")
    yaz("-" * 60, "gri")

def kilitli(dersler: list[Ders], sira: int, kullanici: Kullanici) -> bool:
    """Önceki ders tamamlanmadıysa dersin kilitli olduğunu söyler."""
    return sira > 0 and dersler[sira - 1].id not in kullanici.tamamlanan

def ders_sec(dersler: list[Ders], kullanici: Kullanici) -> Ders | None:
    """Ders listesini gösterir; seçilen dersi veya vazgeçilirse None döndürür."""
    yaz("\nDERSLER", "kalin")
    for sira, ders in enumerate(dersler):
        sonuc = kullanici.tamamlanan.get(ders.id) or {}
        if kilitli(dersler, sira, kullanici):
            durum = "kilitli"
        elif sonuc:
            durum = "★" * int(sonuc.get("yildiz", 0)) + f"  %{sonuc.get('oran', 0)}"
        else:
            durum = "hazır"
        yaz(f"  {sira + 1}) {ders.ad:<26} {durum}")
    secim = secim_al(f"Ders numarası (0-{len(dersler)}, 0 = geri)", 0, len(dersler))
    if secim == 0:
        return None
    if kilitli(dersler, secim - 1, kullanici):
        yaz("Bu ders kilitli. Önce önceki dersi tamamlayın.", "kirmizi")
        devam()
        return None
    return dersler[secim - 1]

def ders_basligi(ders: Ders) -> None:
    """Ders başlangıç ekranını gösterir."""
    yaz()
    yaz("=" * 60, "yesil")
    yaz(f"  {ders.ad}", "kalin")
    yaz(f"  {ders.aciklama}", "gri")
    yaz(f"  {len(ders.kelimeler)} terim · {len(ders.sorular)} soru", "gri")
    yaz("=" * 60, "yesil")
    yaz("Cevaplarda büyük/küçük harf fark etmez.", "gri")
    devam()

def soru_basligi(sira: int, toplam: int) -> None:
    """Sorunun sırasını ve ilerleme çubuğunu gösterir."""
    yaz(f"\nSoru {sira}/{toplam}  {cubuk(100 * (sira - 1) / toplam)}", "mavi")

def soru_sor(soru: Soru) -> str:
    """Soruyu tipine göre gösterir ve kullanıcının cevabını döndürür."""
    yaz(f"\n{soru.metin}", "kalin")
    if soru.tip == "secim":
        secenekler = soru.secenekler[:]
        random.shuffle(secenekler)
        for sira, secenek in enumerate(secenekler, 1):
            yaz(f"  {sira}) {secenek}")
        return secenekler[secim_al("Cevabınız", 1, len(secenekler)) - 1]
    if soru.ipucu:
        yaz(f"İpucu: {soru.ipucu}", "gri")
    return metin_al("Cevabınız")

def geri_bildirim(soru: Soru, dogru: bool, kazanilan: int) -> None:
    """Doğru/yanlış geri bildirimini ve sorunun açıklamasını gösterir."""
    if dogru:
        yaz(f"✔ Doğru! +{kazanilan} XP", "yesil")
    else:
        yaz(f"✖ Yanlış. Doğru cevap: {soru.cevap}", "kirmizi")
    if soru.aciklama:
        yaz(f"  {soru.aciklama}", "gri")

def sonuc_ekrani(ders: Ders, dogru: int, toplam: int, kazanilan: int, yildiz: int) -> None:
    """Ders sonucunu, yıldızları ve kazanılan XP'yi gösterir."""
    oran = round(100 * dogru / toplam) if toplam else 0
    yaz()
    yaz("=" * 60, "sari")
    yaz(f"  {ders.ad} tamamlandı!", "kalin")
    yaz(f"  Doğruluk: %{oran} ({dogru}/{toplam})")
    yaz(f"  Yıldız: {'★' * yildiz}{'☆' * (3 - yildiz)}", "sari")
    yaz(f"  Kazanılan XP: {kazanilan}", "yesil")
    yaz("=" * 60, "sari")
    devam()

def sozluk_ekrani(dersler: list[Ders], kullanici: Kullanici) -> None:
    """Sözlükte arama yapar ve terimleri örnek cümleleriyle listeler."""
    yaz("\nSÖZLÜK", "kalin")
    try:
        sorgu = input("Arama (boş = tümü): ").strip()
    except EOFError:
        sorgu = ""
    sonuc = kelime_ara(dersler, sorgu)
    yaz(f"{len(sonuc)} terim bulundu.", "gri")
    for kelime, ders_adi in sonuc:
        isaret = "✓" if kelime.en in kullanici.ogrenilen else "·"
        yaz(f"  {isaret} {kelime.en:<26} {kelime.tr}  ({ders_adi})")
        if kelime.ornek:
            yaz(f"      {kelime.ornek}", "gri")
    if not sonuc:
        yaz("  Eşleşen terim bulunamadı.", "kirmizi")
    devam()

def istatistik_ekrani(kullanici: Kullanici, dersler: list[Ders]) -> None:
    """XP, seviye, doğruluk ve ders ilerlemesini gösterir."""
    terim = sum(len(ders.kelimeler) for ders in dersler)
    oran = round(100 * kullanici.dogru / kullanici.toplam) if kullanici.toplam else 0
    yaz("\nİSTATİSTİKLER", "kalin")
    yaz("-" * 60)
    yaz(f"  Seviye       : {kullanici.seviye()}  ({kullanici.xp % 150}/150 XP)")
    yaz(f"  Toplam XP    : {kullanici.xp}")
    yaz(f"  Günlük seri  : {kullanici.seri} gün")
    yaz(f"  Doğruluk     : %{oran} ({kullanici.dogru}/{kullanici.toplam})")
    yaz(f"  Dersler      : {len(kullanici.tamamlanan)}/{len(dersler)}")
    yaz(f"  Öğrenilen    : {len(kullanici.ogrenilen)}/{terim} terim")
    yaz(f"  Seviye çubuğu: {cubuk(100 * (kullanici.xp % 150) / 150)}")
    yaz("-" * 60)
    for ders in dersler:
        sonuc = kullanici.tamamlanan.get(ders.id) or {}
        durum = f"★{sonuc.get('yildiz', 0)}  %{sonuc.get('oran', 0)}" if sonuc else "—"
        yaz(f"  {ders.ad:<26} {durum}")
    devam()
