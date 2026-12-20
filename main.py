"""TechLingo: yapay zekâ operatörlüğü için teknik İngilizce öğrenme uygulaması."""
from src import icerik, kayit
from src.arayuz import Uygulama

def main() -> None:
    """Dersleri ve kullanıcıyı yükleyip masaüstü arayüzünü başlatır."""
    dersler = icerik.dersleri_yukle()
    if dersler:
        Uygulama(dersler, kayit.kullanici_yukle()).mainloop()

if __name__ == "__main__":
    main()
