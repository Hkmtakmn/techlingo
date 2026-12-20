"""TechLingo: Tkinter tabanlı, beyaz temalı masaüstü arayüzü."""
import tkinter as tk
from tkinter import messagebox

from . import kayit
from .icerik import kelime_ara
from .modeller import Ders, Kullanici, Soru
from .motor import DOGRU_XP, Oturum

YAZI_TIPI = "Segoe UI"
ARKA = "#ffffff"
YUMUSAK = "#f1f5f9"
SINIR = "#e2e8f0"
METIN = "#0f172a"
GRI = "#64748b"
YESIL = "#0f9d6e"
YESIL_ACIK = "#e7f6ef"
KIRMIZI = "#dc2626"
KIRMIZI_ACIK = "#fee2e2"
ALTIN = "#d97706"
SORU_TURLERI = {
    "secim": "Çoktan Seçmeli",
    "bosluk": "Boşluk Doldurma",
    "yazma": "Yazma",
}


def _yazi(
    ebeveyn, metin, boyut=10, renk=METIN, arka=ARKA, kalin=False, **ek
) -> tk.Label:
    """Biçimlendirilmiş bir etiket üretir."""
    stil = "bold" if kalin else "normal"
    return tk.Label(
        ebeveyn,
        text=metin,
        font=(YAZI_TIPI, boyut, stil),
        fg=renk,
        bg=arka,
        **ek,
    )


def _buton(
    ebeveyn, metin, komut, arka=YESIL, yazi_renk="#ffffff",
    padx=14, pady=7, **ek,
) -> tk.Button:
    """Düz görünümlü, tıklanabilir bir düğme üretir."""
    return tk.Button(
        ebeveyn,
        text=metin,
        command=komut,
        font=(YAZI_TIPI, 10, "bold"),
        bg=arka,
        fg=yazi_renk,
        activebackground=arka,
        activeforeground=yazi_renk,
        relief="flat",
        bd=0,
        highlightthickness=0,
        padx=padx,
        pady=pady,
        cursor="hand2",
        **ek,
    )


def _girdi(ebeveyn, genislik=30, boyut=12) -> tk.Entry:
    """İnce çerçeveli, odaklanınca yeşillenen bir giriş alanı üretir."""
    return tk.Entry(
        ebeveyn,
        font=(YAZI_TIPI, boyut),
        width=genislik,
        relief="flat",
        bg=YUMUSAK,
        fg=METIN,
        insertbackground=METIN,
        highlightthickness=1,
        highlightbackground=SINIR,
        highlightcolor=YESIL,
    )


def _metin(ebeveyn, boyut=10) -> tk.Text:
    """Etiketli, kaydırmalı bir metin alanı üretir."""
    kutu = tk.Text(
        ebeveyn,
        font=(YAZI_TIPI, boyut),
        bg=ARKA,
        fg=METIN,
        relief="flat",
        bd=0,
        highlightthickness=1,
        highlightbackground=SINIR,
        padx=12,
        pady=10,
        wrap="word",
        cursor="arrow",
    )
    kutu.tag_configure("baslik", font=(YAZI_TIPI, 11, "bold"))
    kutu.tag_configure("gri", foreground=GRI, font=(YAZI_TIPI, 9))
    kutu.tag_configure(
        "yesil", foreground=YESIL, font=(YAZI_TIPI, 10, "bold")
    )
    return kutu


def _cerceve(ebeveyn: tk.Widget, zemin: str = ARKA) -> tk.Frame:
    """İnce çerçeveli bir kapsayıcı üretir."""
    return tk.Frame(
        ebeveyn, bg=zemin, highlightbackground=SINIR, highlightthickness=1
    )


def _yildizlar(yildiz: int) -> str:
    """Dolu ve boş yıldızlardan üç karakterlik puan metni üretir."""
    return "★" * yildiz + "☆" * (3 - yildiz)


class Uygulama(tk.Tk):
    """Ana pencere: üst gezinme çubuğu ve tüm ekranları yönetir."""

    def __init__(self, dersler: list[Ders], kullanici: Kullanici) -> None:
        """Pencereyi kurar; ilerleme yoksa karşılama ekranını açar."""
        super().__init__()
        self.dersler = dersler
        self.kullanici = kullanici
        self.oturum: Oturum | None = None
        self.cevaplandi = False
        self.ilk = not kayit.ILERLEME_DOSYASI.exists()
        self.title("TechLingo — Yapay Zekâ İçin Teknik İngilizce")
        self.configure(bg=ARKA)
        self.minsize(900, 600)
        x = (self.winfo_screenwidth() - 1040) // 2
        y = (self.winfo_screenheight() - 660) // 3
        self.geometry(f"1040x660+{x}+{y}")
        self._kur()
        self.protocol("WM_DELETE_WINDOW", self.cikis)
        if self.ilk:
            self.giris_ekrani()
        else:
            self.dersler_ekrani()

    def _kur(self) -> None:
        """Üst gezinme çubuğunu ve boş içerik alanını oluşturur."""
        ust = tk.Frame(self, bg=ARKA)
        ust.pack(fill="x")
        _yazi(ust, "TechLingo", 18, YESIL, kalin=True).pack(
            side="left", padx=(26, 18), pady=12
        )
        self.dugmeler = {}
        sekmeler = (
            ("dersler", "Dersler", self.dersler_ekrani),
            ("sozluk", "Sözlük", self.sozluk_ekrani),
            ("istatistik", "İstatistikler", self.istatistik_ekrani),
        )
        for anahtar, etiket, komut in sekmeler:
            dugme = _buton(ust, etiket, komut, ARKA, GRI, padx=12)
            dugme.pack(side="left", padx=2)
            self.dugmeler[anahtar] = dugme
        _buton(ust, "Çıkış", self.cikis, ARKA, GRI, padx=12).pack(
            side="right", padx=(6, 22)
        )
        self.profil = _yazi(ust, "", 9, GRI)
        self.profil.pack(side="right", padx=8)
        tk.Frame(self, bg=SINIR, height=1).pack(fill="x")
        self.icerik = tk.Frame(self, bg=ARKA)
        self.icerik.pack(fill="both", expand=True)

    def _profili_guncelle(self) -> None:
        """Üst çubuktaki profil özetini güncel kullanıcıya göre yeniler."""
        kullanici = self.kullanici
        metin = (
            f"{kullanici.ad}   ·   Seviye {kullanici.seviye()}   ·   "
            f"{kullanici.xp} XP   ·   {kullanici.seri} gün seri"
        )
        self.profil.config(text=metin)

    def _kaydet(self) -> bool:
        """İlerlemeyi dosyaya yazar; başarısızsa kullanıcıyı uyarır."""
        if kayit.kullanici_kaydet(self.kullanici):
            return True
        messagebox.showwarning(
            "TechLingo",
            "İlerleme dosyası kaydedilemedi. Disk alanını ve klasör "
            "izinlerini kontrol edin.",
            parent=self,
        )
        return False

    def _hazirla(self, anahtar: str, baslik: str = "") -> tk.Frame:
        """İçerik alanını temizler, menüyü boyar ve sayfa döndürür."""
        for parca in self.icerik.winfo_children():
            parca.destroy()
        for ad, dugme in self.dugmeler.items():
            if ad == anahtar:
                dugme.config(bg=YESIL_ACIK, fg=YESIL)
            else:
                dugme.config(bg=ARKA, fg=GRI)
        self._profili_guncelle()
        sayfa = tk.Frame(self.icerik, bg=ARKA)
        sayfa.pack(fill="both", expand=True, padx=36, pady=22)
        if baslik:
            _yazi(sayfa, baslik, 20, METIN, kalin=True).pack(
                anchor="w", pady=(0, 4)
            )
        return sayfa

    def giris_ekrani(self) -> None:
        """İlk açılışta kullanıcının adını alan karşılama ekranını açar."""
        perde = tk.Frame(self, bg=ARKA)
        perde.place(x=0, y=0, relwidth=1, relheight=1)
        kart = _cerceve(perde)
        kart.place(relx=0.5, rely=0.44, anchor="center")
        kutu = tk.Frame(kart, bg=ARKA)
        kutu.pack(padx=56, pady=40)
        _yazi(kutu, "TechLingo", 32, YESIL, kalin=True).pack()
        _yazi(kutu, "Yapay zekâ için teknik İngilizce", 13, GRI).pack(
            pady=(2, 28)
        )
        _yazi(kutu, "Adınız", 10, METIN, kalin=True).pack(anchor="w")
        alan = _girdi(kutu, 28, 13)
        alan.pack(pady=(6, 18), ipady=6)
        alan.focus_set()

        def basla(_olay=None) -> None:
            """Adı en fazla 20 karakterle kaydedip derslere geçer."""
            self.kullanici.ad = alan.get().strip()[:20] or "Öğrenci"
            self._kaydet()
            self.ilk = False
            perde.destroy()
            self.dersler_ekrani()

        _buton(kutu, "Başla", basla, padx=44).pack()
        alan.bind("<Return>", basla)

    def dersler_ekrani(self) -> None:
        """Ders kartlarını kilit, yıldız ve ilerleme bilgisiyle listeler."""
        self.oturum = None
        sayfa = self._hazirla("dersler", "Dersler")
        dersler = self.dersler
        terim = sum(len(ders.kelimeler) for ders in dersler)
        soru = sum(len(ders.sorular) for ders in dersler)
        ozet = (
            f"{len(dersler)} ders · {soru} soru · {terim} terim — "
            "sıradaki ders, önceki tamamlanınca açılır."
        )
        _yazi(sayfa, ozet, 10, GRI).pack(anchor="w", pady=(0, 10))
        for sira, ders in enumerate(dersler):
            self._ders_karti(sayfa, sira, ders)

    def _ders_karti(self, sayfa: tk.Frame, sira: int, ders: Ders) -> None:
        """Tek bir dersin kilit, yıldız ve eylem düğmeli kartını çizer."""
        kart = _cerceve(sayfa, YUMUSAK)
        kart.pack(fill="x", pady=4)
        sol = tk.Frame(kart, bg=YUMUSAK)
        sol.pack(side="left", fill="x", expand=True, padx=18, pady=9)
        _yazi(sol, ders.ad, 12, METIN, YUMUSAK, kalin=True).pack(anchor="w")
        alt = (
            f"{ders.aciklama}  ·  {len(ders.kelimeler)} terim  ·  "
            f"{len(ders.sorular)} soru"
        )
        _yazi(sol, alt, 9, GRI, YUMUSAK).pack(anchor="w")
        sag = tk.Frame(kart, bg=YUMUSAK)
        sag.pack(side="right", padx=18)
        kilitli = (
            sira > 0
            and self.dersler[sira - 1].id not in self.kullanici.tamamlanan
        )
        sonuc = self.kullanici.tamamlanan.get(ders.id)
        if kilitli:
            _buton(
                sag, "Kilitli", lambda: None, SINIR, "#94a3b8",
                state="disabled", disabledforeground="#94a3b8",
            ).pack()
        elif sonuc:
            yildizlar = _yildizlar(int(sonuc["yildiz"]))
            _yazi(
                sag, f"{yildizlar}   %{sonuc['oran']}", 11, ALTIN,
                YUMUSAK, kalin=True,
            ).pack(side="left", padx=(0, 12))
            _buton(
                sag, "Tekrar Et", lambda d=ders: self.derse_basla(d),
                YESIL_ACIK, YESIL,
            ).pack(side="left")
        else:
            _buton(
                sag, "Başla", lambda d=ders: self.derse_basla(d)
            ).pack(side="left")

    def derse_basla(self, ders: Ders) -> None:
        """Dersi kilit kontrolünden geçirip yeni bir oturum başlatır."""
        sira = self.dersler.index(ders)
        onceki_tamam = (
            sira == 0
            or self.dersler[sira - 1].id in self.kullanici.tamamlanan
        )
        if onceki_tamam:
            self.oturum = Oturum(ders, self.kullanici)
            self.soru_ekrani()

    def soru_ekrani(self) -> None:
        """Aktif oturumun sıradaki sorusunu ve cevap alanını çizer."""
        oturum = self.oturum
        soru = oturum.guncel()
        sayfa = self._hazirla("dersler")
        ust = tk.Frame(sayfa, bg=ARKA)
        ust.pack(fill="x")
        _yazi(ust, oturum.ders.ad, 19, METIN, kalin=True).pack(side="left")
        ilerleme = f"Soru {oturum.sira + 1} / {len(oturum.sorular)}"
        _yazi(ust, ilerleme, 11, GRI, kalin=True).pack(side="right")
        ray = tk.Frame(sayfa, bg=SINIR, height=7)
        ray.pack(fill="x", pady=(10, 4))
        self.cubuk = tk.Frame(ray, bg=YESIL, height=7)
        oran = oturum.sira / len(oturum.sorular)
        self.cubuk.place(relx=0, rely=0, relheight=1, relwidth=oran)
        soru_turu = SORU_TURLERI.get(soru.tip, "Soru")
        _yazi(
            sayfa, soru_turu, 9, YESIL, YESIL_ACIK, kalin=True,
            padx=10, pady=3,
        ).pack(anchor="w", pady=(20, 10))
        _yazi(
            sayfa, soru.metin, 17, METIN, kalin=True,
            wraplength=780, justify="left",
        ).pack(anchor="w")
        if soru.ipucu and soru.tip != "secim":
            _yazi(
                sayfa, f"İpucu: {soru.ipucu}", 10, GRI,
                wraplength=780, justify="left",
            ).pack(anchor="w", pady=(8, 0))
        alan = tk.Frame(sayfa, bg=ARKA)
        alan.pack(fill="x", pady=(24, 0))
        self.cevaplandi = False
        if soru.tip == "secim":
            self._secenekleri_ciz(alan, oturum)
        else:
            self._girdi_alani_ciz(alan)
        self.geri_alani = tk.Frame(sayfa, bg=ARKA)
        self.geri_alani.pack(fill="x", pady=(20, 0))

    def _secenekleri_ciz(self, alan: tk.Frame, oturum: Oturum) -> None:
        """Çoktan seçmeli sorunun seçenek düğmelerini oluşturur."""
        self.secenek_dugmeleri = []
        for secenek in oturum.secenekler():
            dugme = tk.Button(
                alan,
                text=f"   {secenek}",
                font=(YAZI_TIPI, 11),
                bg=YUMUSAK,
                fg=METIN,
                activebackground=YESIL_ACIK,
                activeforeground=YESIL,
                relief="flat",
                bd=0,
                highlightthickness=0,
                anchor="w",
                padx=12,
                pady=10,
                cursor="hand2",
                command=lambda s=secenek: self.cevapla(s),
            )
            dugme.pack(fill="x", pady=4)
            self.secenek_dugmeleri.append((dugme, secenek))
            dugme.bind("<Enter>", lambda e, d=dugme: self._uzerine_gel(d))
            dugme.bind("<Leave>", lambda e, d=dugme: self._uzerinden_cik(d))

    def _uzerine_gel(self, dugme: tk.Button) -> None:
        """Fare seçeneğin üzerindeyken cevaplanmadıysa rengi koyulaştırır."""
        if not self.cevaplandi:
            dugme.config(bg="#e4e9f0")

    def _uzerinden_cik(self, dugme: tk.Button) -> None:
        """Fare seçenekten ayrılınca cevaplanmadıysa rengi geri getirir."""
        if not self.cevaplandi:
            dugme.config(bg=YUMUSAK)

    def _girdi_alani_ciz(self, alan: tk.Frame) -> None:
        """Boşluk doldurma ve yazma soruları için giriş alanını çizer."""
        satir = tk.Frame(alan, bg=ARKA)
        satir.pack(anchor="w")
        self.girdi = _girdi(satir, 32, 13)
        self.girdi.pack(side="left", ipady=7)
        self.girdi.focus_set()
        self.girdi.bind(
            "<Return>", lambda _olay: self.cevapla(self.girdi.get())
        )
        self.cevap_dugmesi = _buton(
            satir, "Cevapla", lambda: self.cevapla(self.girdi.get())
        )
        self.cevap_dugmesi.pack(side="left", padx=(10, 0), ipady=3)

    def _secenekleri_boya(self, soru: Soru, cevap: str) -> None:
        """Cevaplanan seçenekleri doğru/yanlış durumuna göre renklendirir."""
        for dugme, secenek in self.secenek_dugmeleri:
            if soru.kontrol(secenek):
                renk, zemin = YESIL, YESIL_ACIK
            elif secenek == cevap:
                renk, zemin = KIRMIZI, KIRMIZI_ACIK
            else:
                renk, zemin = GRI, YUMUSAK
            dugme.config(
                bg=zemin, fg=renk,
                activebackground=zemin, activeforeground=renk,
            )

    def cevapla(self, cevap: str) -> None:
        """Cevabı değerlendirir, geri bildirimi ve sonraki düğmeyi gösterir."""
        cevap = cevap.strip()
        if not self.oturum or self.cevaplandi or not cevap:
            return
        self.cevaplandi = True
        oturum = self.oturum
        soru = oturum.guncel()
        dogru = oturum.cevapla(cevap)
        self._profili_guncelle()
        oran = (oturum.sira + 1) / len(oturum.sorular)
        self.cubuk.place_configure(relwidth=oran)
        if soru.tip == "secim":
            self._secenekleri_boya(soru, cevap)
        else:
            self.girdi.config(
                state="readonly", readonlybackground=YUMUSAK, fg=METIN
            )
            self.cevap_dugmesi.config(state="disabled")
        if dogru:
            _yazi(
                self.geri_alani, f"✔ Doğru!  +{DOGRU_XP} XP", 13,
                YESIL, kalin=True,
            ).pack(anchor="w")
        else:
            _yazi(
                self.geri_alani, f"✖ Yanlış.  Doğru cevap: {soru.cevap}",
                13, KIRMIZI, kalin=True,
            ).pack(anchor="w")
        if soru.aciklama:
            _yazi(
                self.geri_alani, soru.aciklama, 10, GRI,
                wraplength=780, justify="left",
            ).pack(anchor="w", pady=(4, 0))
        son_soru = oturum.sira == len(oturum.sorular) - 1
        metin = "Sonucu Gör →" if son_soru else "Sonraki Soru →"
        _buton(self.geri_alani, metin, self.sonraki).pack(
            anchor="e", pady=(18, 0)
        )

    def sonraki(self) -> None:
        """Sonraki soruya geçer; ders bittiyse kaydedip sonucu gösterir."""
        if self.oturum.ilerle():
            self._kaydet()
            self.sonuc_ekrani()
        else:
            self.soru_ekrani()

    def sonuc_ekrani(self) -> None:
        """Ders sonucunu yıldız, doğruluk ve kazanılan XP ile gösterir."""
        oturum = self.oturum
        sayfa = self._hazirla("dersler")
        kutu = _cerceve(sayfa, YUMUSAK)
        kutu.pack(fill="x", pady=(12, 0))
        ic = tk.Frame(kutu, bg=YUMUSAK)
        ic.pack(padx=40, pady=34)
        tam = oturum.dogru == len(oturum.sorular)
        baslik = "Mükemmel! Ders tamamlandı." if tam else "Ders tamamlandı!"
        _yazi(ic, baslik, 21, METIN, YUMUSAK, kalin=True).pack()
        _yazi(ic, oturum.ders.ad, 12, GRI, YUMUSAK).pack(pady=(2, 14))
        yildiz = int(oturum.sonuc["yildiz"])
        _yazi(ic, _yildizlar(yildiz), 36, ALTIN, YUMUSAK).pack()
        ozet = (
            f"Doğruluk %{oturum.sonuc['oran']} "
            f"({oturum.dogru}/{len(oturum.sorular)})   ·   "
            f"Kazanılan +{oturum.kazanilan} XP"
        )
        _yazi(ic, ozet, 12, METIN, YUMUSAK, kalin=True).pack(
            pady=(10, 24)
        )
        dugmeler = tk.Frame(ic, bg=YUMUSAK)
        dugmeler.pack()
        _buton(
            dugmeler, "Tekrar Dene", lambda: self.derse_basla(oturum.ders),
            YESIL_ACIK, YESIL,
        ).pack(side="left", padx=6)
        _buton(dugmeler, "Derslere Dön", self.dersler_ekrani).pack(
            side="left", padx=6
        )

    def sozluk_ekrani(self) -> None:
        """Sözlükte İngilizce veya Türkçe canlı arama yapılmasını sağlar."""
        sayfa = self._hazirla("sozluk", "Sözlük")
        aciklama = (
            "İngilizce veya Türkçe yazarak arayın; öğrenilen terimler "
            "✓ ile işaretlenir."
        )
        _yazi(sayfa, aciklama, 10, GRI).pack(anchor="w", pady=(0, 10))
        arama = _girdi(sayfa, 40, 11)
        arama.pack(fill="x", ipady=6, pady=(0, 10))
        arama.focus_set()
        metin = _metin(sayfa)
        metin.pack(fill="both", expand=True)

        def doldur(_olay=None) -> None:
            """Arama kutusuna göre sözlük sonuçlarını yeniden yazar."""
            sonuc = kelime_ara(self.dersler, arama.get())
            metin.config(state="normal")
            metin.delete("1.0", "end")
            if not sonuc:
                metin.insert("end", "Eşleşen terim bulunamadı.", "gri")
            for kelime, ders_adi in sonuc:
                ogrenildi = kelime.en in self.kullanici.ogrenilen
                metin.insert("end", "✓  " if ogrenildi else "•  ", "yesil")
                metin.insert("end", f"{kelime.en}  ", "baslik")
                metin.insert(
                    "end", f"—  {kelime.tr}   ({ders_adi})\n", "gri"
                )
                if kelime.ornek:
                    metin.insert(
                        "end", f"     {kelime.ornek}\n\n", "gri"
                    )
            metin.config(state="disabled")

        arama.bind("<KeyRelease>", doldur)
        doldur()

    def istatistik_ekrani(self) -> None:
        """XP, seviye, doğruluk ve ders bazlı ilerlemeyi gösterir."""
        sayfa = self._hazirla("istatistik", "İstatistikler")
        kullanici = self.kullanici
        terim = sum(len(ders.kelimeler) for ders in self.dersler)
        oran = 0
        if kullanici.toplam:
            oran = round(100 * kullanici.dogru / kullanici.toplam)
        ozet = (
            f"Seviye {kullanici.seviye()}   ·   {kullanici.xp} XP   ·   "
            f"{kullanici.seri} gün seri   ·   Doğruluk %{oran} "
            f"({kullanici.dogru}/{kullanici.toplam})"
        )
        _yazi(sayfa, ozet, 13, METIN, kalin=True).pack(
            anchor="w", pady=(4, 4)
        )
        ray = tk.Frame(sayfa, bg=SINIR, height=7)
        ray.pack(fill="x", pady=(4, 16))
        doluluk = (kullanici.xp % 150) / 150
        tk.Frame(ray, bg=YESIL, height=7).place(
            relx=0, rely=0, relheight=1, relwidth=doluluk
        )
        ilerleme = (
            f"Ders ilerlemesi  ·  {len(kullanici.tamamlanan)}/"
            f"{len(self.dersler)} ders  ·  "
            f"{len(kullanici.ogrenilen)}/{terim} terim"
        )
        _yazi(sayfa, ilerleme, 12, METIN, kalin=True).pack(
            anchor="w", pady=(0, 4)
        )
        for ders in self.dersler:
            self._ders_satiri(
                sayfa, ders, kullanici.tamamlanan.get(ders.id)
            )
        dugmeler = tk.Frame(sayfa, bg=ARKA)
        dugmeler.pack(anchor="w", pady=(18, 0))
        _buton(
            dugmeler, "Rapor Oluştur", self.rapor_olustur,
            YESIL_ACIK, YESIL,
        ).pack(side="left", padx=(0, 8))
        _buton(
            dugmeler, "İlerlemeyi Sıfırla", self.sifirla,
            KIRMIZI_ACIK, KIRMIZI,
        ).pack(side="left")

    def _ders_satiri(
        self, sayfa: tk.Frame, ders: Ders, sonuc: dict | None
    ) -> None:
        """İstatistik ekranında tek bir dersin ilerleme satırını çizer."""
        satir = tk.Frame(sayfa, bg=ARKA)
        satir.pack(fill="x", pady=4)
        _yazi(satir, ders.ad, 10, METIN).pack(side="left")
        if sonuc:
            yildizlar = _yildizlar(int(sonuc["yildiz"]))
            _yazi(
                satir, f"{yildizlar}   %{sonuc['oran']}", 10, ALTIN,
                kalin=True,
            ).pack(side="right")
        else:
            _yazi(satir, "Henüz tamamlanmadı", 10, GRI).pack(side="right")

    def rapor_olustur(self) -> None:
        """İlerleme raporunu dosyaya yazar ve sonucu bildirir."""
        yol = kayit.rapor_yaz(self.kullanici, self.dersler)
        if yol:
            mesaj = f"Rapor kaydedildi:\n{yol}"
        else:
            mesaj = "Rapor oluşturulamadı."
        messagebox.showinfo("TechLingo", mesaj, parent=self)

    def sifirla(self) -> None:
        """Onay alarak tüm ilerlemeyi sıfırlar."""
        soru = (
            "Tüm ilerlemeniz ve XP'niz silinsin mi?\n"
            "Bu işlem geri alınamaz."
        )
        if not messagebox.askyesno(
            "İlerlemeyi Sıfırla", soru, parent=self
        ):
            return
        if not kayit.ilerlemeyi_sifirla():
            messagebox.showwarning(
                "TechLingo",
                "İlerleme dosyası silinemedi; yeni ilerleme dosyanın "
                "üzerine yazılacak.",
                parent=self,
            )
        self.oturum = None
        self.kullanici = Kullanici(ad=self.kullanici.ad)
        self._kaydet()
        self.dersler_ekrani()

    def cikis(self) -> None:
        """İlerlemeyi kaydedip pencereyi kapatır."""
        if not self.ilk:
            self._kaydet()
        self.destroy()
