"""TechLingo: yapay zeka operatörlüğü için teknik İngilizce öğrenme uygulaması."""
import sys

from src import arayuz, icerik, kayit, motor
from src.modeller import Kullanici

def main() -> None:
    """Uygulamayı başlatır ve ana menüyü döngüde çalıştırır."""
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    dersler = icerik.dersleri_yukle()
    if not dersler:
        return
    kullanici = kayit.kullanici_yukle()
    if not kayit.ILERLEME_DOSYASI.exists():
        kullanici.ad = arayuz.metin_al("Adınız", "Öğrenci")
        kayit.kullanici_kaydet(kullanici)
    while True:
        arayuz.karsilama(kullanici, dersler)
        secim = arayuz.secim_al("Seçiminiz (0-5)", 0, 5)
        if secim == 0:
            kayit.kullanici_kaydet(kullanici)
            arayuz.yaz("\nGörüşmek üzere!", "yesil")
            break
        if secim == 1:
            ders = arayuz.ders_sec(dersler, kullanici)
            if ders:
                motor.ders_calistir(ders, kullanici)
                kayit.kullanici_kaydet(kullanici)
        elif secim == 2:
            arayuz.sozluk_ekrani(dersler, kullanici)
        elif secim == 3:
            arayuz.istatistik_ekrani(kullanici, dersler)
        elif secim == 4:
            yol = kayit.rapor_yaz(kullanici, dersler)
            if yol:
                arayuz.yaz(f"\nRapor oluşturuldu: {yol}", "yesil")
            arayuz.devam()
        elif secim == 5 and arayuz.onay_al("Tüm ilerleme silinsin mi?"):
            kayit.ilerlemeyi_sifirla()
            kullanici = Kullanici(ad=kullanici.ad)
            kayit.kullanici_kaydet(kullanici)
            arayuz.yaz("İlerleme sıfırlandı.", "sari")
            arayuz.devam()

if __name__ == "__main__":
    main()
