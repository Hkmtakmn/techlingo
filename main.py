"""TechLingo: yapay zekâ operatörlüğü için teknik İngilizce uygulaması."""
from tkinter import messagebox

from src import icerik, kayit
from src.arayuz import Uygulama


def main() -> None:
    """Dersleri ve kullanıcıyı yükleyip masaüstü arayüzünü başlatır."""
    dersler = icerik.dersleri_yukle()
    if not dersler:
        messagebox.showerror(
            "TechLingo",
            "Ders içeriği yüklenemedi. data/dersler.json dosyasını "
            "kontrol edin.",
        )
        return
    Uygulama(dersler, kayit.kullanici_yukle()).mainloop()


if __name__ == "__main__":
    main()
