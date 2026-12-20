"""TechLingo: Tkinter tabanlı, beyaz temalı masaüstü arayüzü."""
import tkinter as tk
from tkinter import messagebox

from . import kayit
from .icerik import kelime_ara
from .modeller import Ders, Kullanici
from .motor import DOGRU_XP, Oturum

F = "Segoe UI"
BG, YUMUSAK, SINIR, METIN, GRI = "#ffffff", "#f1f5f9", "#e2e8f0", "#0f172a", "#64748b"
YESIL, YESIL_ACIK, KIRMIZI, KIRMIZI_ACIK, ALTIN = "#0f9d6e", "#e7f6ef", "#dc2626", "#fee2e2", "#d97706"
TURLER = {"secim": "Çoktan Seçmeli", "bosluk": "Boşluk Doldurma", "yazma": "Yazma"}

def _yazi(ebeveyn, metin, boyut=10, renk=METIN, bg=BG, kalin=False, **ek) -> tk.Label:
    """Biçimlendirilmiş bir etiket üretir."""
    return tk.Label(ebeveyn, text=metin, font=(F, boyut, "bold" if kalin else "normal"), fg=renk, bg=bg, **ek)

def _buton(ebeveyn, metin, komut, bg=YESIL, fg="#ffffff", padx=14, pady=7, **ek) -> tk.Button:
    """Düz görünümlü, tıklanabilir bir düğme üretir."""
    return tk.Button(ebeveyn, text=metin, command=komut, font=(F, 10, "bold"), bg=bg, fg=fg, activebackground=bg, activeforeground=fg,
                     relief="flat", bd=0, highlightthickness=0, padx=padx, pady=pady, cursor="hand2", **ek)

def _girdi(ebeveyn, genislik=30, boyut=12) -> tk.Entry:
    """İnce çerçeveli, odaklanınca yeşillenen bir giriş alanı üretir."""
    return tk.Entry(ebeveyn, font=(F, boyut), width=genislik, relief="flat", bg=YUMUSAK, fg=METIN, insertbackground=METIN,
                    highlightthickness=1, highlightbackground=SINIR, highlightcolor=YESIL)

def _metin(ebeveyn, boyut=10) -> tk.Text:
    """Etiketli, kaydırmalı bir metin alanı üretir."""
    metin = tk.Text(ebeveyn, font=(F, boyut), bg=BG, fg=METIN, relief="flat", bd=0, highlightthickness=1, highlightbackground=SINIR,
                    padx=12, pady=10, wrap="word", cursor="arrow")
    metin.tag_configure("baslik", font=(F, 11, "bold")); metin.tag_configure("gri", foreground=GRI, font=(F, 9))
    metin.tag_configure("yesil", foreground=YESIL, font=(F, 10, "bold"))
    return metin

class Uygulama(tk.Tk):
    """Ana pencere: üst gezinme çubuğu ve tüm ekranları yönetir."""

    def __init__(self, dersler: list[Ders], kullanici: Kullanici) -> None:
        super().__init__()
        self.dersler, self.kullanici, self.oturum, self.cevaplandi = dersler, kullanici, None, False
        self.ilk = not kayit.ILERLEME_DOSYASI.exists()
        self.title("TechLingo — Yapay Zekâ İçin Teknik İngilizce"); self.configure(bg=BG); self.minsize(900, 600)
        x, y = (self.winfo_screenwidth() - 1040) // 2, (self.winfo_screenheight() - 660) // 3
        self.geometry(f"1040x660+{x}+{y}")
        self._kur(); self.protocol("WM_DELETE_WINDOW", self.cikis)
        (self.giris_ekrani if self.ilk else self.dersler_ekrani)()

    def _kur(self) -> None:
        """Üst çubuğu ve boş içerik alanını oluşturur."""
        ust = tk.Frame(self, bg=BG); ust.pack(fill="x")
        _yazi(ust, "TechLingo", 18, YESIL, kalin=True).pack(side="left", padx=(26, 18), pady=12)
        self.dugmeler = {}
        for anahtar, etiket, komut in (("dersler", "Dersler", self.dersler_ekrani), ("sozluk", "Sözlük", self.sozluk_ekrani),
                                       ("istatistik", "İstatistikler", self.istatistik_ekrani)):
            self.dugmeler[anahtar] = _buton(ust, etiket, komut, BG, GRI, padx=12)
            self.dugmeler[anahtar].pack(side="left", padx=2)
        _buton(ust, "Çıkış", self.cikis, BG, GRI, padx=12).pack(side="right", padx=(6, 22))
        self.profil = _yazi(ust, "", 9, GRI); self.profil.pack(side="right", padx=8)
        tk.Frame(self, bg=SINIR, height=1).pack(fill="x")
        self.icerik = tk.Frame(self, bg=BG); self.icerik.pack(fill="both", expand=True)

    def _hazirla(self, anahtar: str, baslik: str = "") -> tk.Frame:
        """İçerik alanını temizler, menüyü boyar ve sayfa çerçevesi döndürür."""
        for parca in self.icerik.winfo_children():
            parca.destroy()
        for ad, dugme in self.dugmeler.items():
            dugme.config(bg=YESIL_ACIK if ad == anahtar else BG, fg=YESIL if ad == anahtar else GRI)
        k = self.kullanici
        self.profil.config(text=f"{k.ad}   ·   Seviye {k.seviye()}   ·   {k.xp} XP   ·   {k.seri} gün seri")
        sayfa = tk.Frame(self.icerik, bg=BG); sayfa.pack(fill="both", expand=True, padx=36, pady=22)
        if baslik:
            _yazi(sayfa, baslik, 20, METIN, kalin=True).pack(anchor="w", pady=(0, 4))
        return sayfa

    def giris_ekrani(self) -> None:
        """İlk açılışta ad alan karşılama ekranını gösterir."""
        perde = tk.Frame(self, bg=BG); perde.place(x=0, y=0, relwidth=1, relheight=1)
        kart = tk.Frame(perde, bg=BG, highlightbackground=SINIR, highlightthickness=1); kart.place(relx=0.5, rely=0.44, anchor="center")
        kutu = tk.Frame(kart, bg=BG); kutu.pack(padx=56, pady=40)
        _yazi(kutu, "TechLingo", 32, YESIL, kalin=True).pack()
        _yazi(kutu, "Yapay zekâ için teknik İngilizce", 13, GRI).pack(pady=(2, 28))
        _yazi(kutu, "Adınız", 10, METIN, kalin=True).pack(anchor="w")
        alan = _girdi(kutu, 28, 13); alan.pack(pady=(6, 18), ipady=6); alan.focus_set()
        def basla(_olay=None) -> None:
            self.kullanici.ad = alan.get().strip() or "Öğrenci"
            kayit.kullanici_kaydet(self.kullanici)
            self.ilk = False; perde.destroy(); self.dersler_ekrani()
        _buton(kutu, "Başla", basla, padx=44).pack(); alan.bind("<Return>", basla)

    def dersler_ekrani(self) -> None:
        """Ders kartlarını kilit, yıldız ve ilerleme bilgisiyle listeler."""
        self.oturum = None; sayfa = self._hazirla("dersler", "Dersler")
        terim, soru = sum(len(d.kelimeler) for d in self.dersler), sum(len(d.sorular) for d in self.dersler)
        _yazi(sayfa, f"{len(self.dersler)} ders · {soru} soru · {terim} terim — sıradaki ders, önceki tamamlanınca açılır.", 10, GRI).pack(anchor="w", pady=(0, 10))
        for sira, ders in enumerate(self.dersler):
            kart = tk.Frame(sayfa, bg=YUMUSAK, highlightbackground=SINIR, highlightthickness=1); kart.pack(fill="x", pady=4)
            sol = tk.Frame(kart, bg=YUMUSAK); sol.pack(side="left", fill="x", expand=True, padx=18, pady=9)
            _yazi(sol, ders.ad, 12, METIN, YUMUSAK, kalin=True).pack(anchor="w")
            _yazi(sol, f"{ders.aciklama}  ·  {len(ders.kelimeler)} terim  ·  {len(ders.sorular)} soru", 9, GRI, YUMUSAK).pack(anchor="w")
            sag = tk.Frame(kart, bg=YUMUSAK); sag.pack(side="right", padx=18)
            sonuc = self.kullanici.tamamlanan.get(ders.id)
            if sira and self.dersler[sira - 1].id not in self.kullanici.tamamlanan:
                _buton(sag, "Kilitli", lambda: None, SINIR, "#94a3b8", state="disabled", disabledforeground="#94a3b8").pack()
            elif sonuc:
                y = int(sonuc["yildiz"])
                _yazi(sag, "★" * y + "☆" * (3 - y) + f"   %{sonuc['oran']}", 11, ALTIN, YUMUSAK, kalin=True).pack(side="left", padx=(0, 12))
                _buton(sag, "Tekrar Et", lambda d=ders: self.derse_basla(d), YESIL_ACIK, YESIL).pack(side="left")
            else:
                _buton(sag, "Başla", lambda d=ders: self.derse_basla(d)).pack(side="left")

    def derse_basla(self, ders: Ders) -> None:
        """Dersi kilit kontrolünden geçirip yeni bir oturum başlatır."""
        sira = self.dersler.index(ders)
        if not (sira and self.dersler[sira - 1].id not in self.kullanici.tamamlanan):
            self.oturum = Oturum(ders, self.kullanici); self.soru_ekrani()

    def soru_ekrani(self) -> None:
        """Aktif oturumun sıradaki sorusunu ve cevap alanını çizer."""
        o, soru = self.oturum, self.oturum.guncel()
        sayfa = self._hazirla("dersler"); ust = tk.Frame(sayfa, bg=BG); ust.pack(fill="x")
        _yazi(ust, o.ders.ad, 19, METIN, kalin=True).pack(side="left")
        _yazi(ust, f"Soru {o.sira + 1} / {len(o.sorular)}", 11, GRI, kalin=True).pack(side="right")
        ray = tk.Frame(sayfa, bg=SINIR, height=7); ray.pack(fill="x", pady=(10, 4))
        self.cubuk = tk.Frame(ray, bg=YESIL, height=7); self.cubuk.place(relx=0, rely=0, relheight=1, relwidth=o.sira / len(o.sorular))
        _yazi(sayfa, TURLER.get(soru.tip, "Soru"), 9, YESIL, YESIL_ACIK, kalin=True, padx=10, pady=3).pack(anchor="w", pady=(20, 10))
        _yazi(sayfa, soru.metin, 17, METIN, kalin=True, wraplength=780, justify="left").pack(anchor="w")
        if soru.ipucu and soru.tip != "secim":
            _yazi(sayfa, f"İpucu: {soru.ipucu}", 10, GRI, wraplength=780, justify="left").pack(anchor="w", pady=(8, 0))
        alan = tk.Frame(sayfa, bg=BG); alan.pack(fill="x", pady=(24, 0)); self.cevaplandi = False
        if soru.tip == "secim":
            self.secenek_dugmeleri = []
            for secenek in o.secenekler():
                d = tk.Button(alan, text=f"   {secenek}", font=(F, 11), bg=YUMUSAK, fg=METIN, activebackground=YESIL_ACIK, activeforeground=YESIL,
                              relief="flat", bd=0, highlightthickness=0, anchor="w", padx=12, pady=10,
                              cursor="hand2", command=lambda s=secenek: self.cevapla(s))
                d.pack(fill="x", pady=4); self.secenek_dugmeleri.append((d, secenek))
                d.bind("<Enter>", lambda e, x=d: x.config(bg="#e4e9f0") if not self.cevaplandi else None)
                d.bind("<Leave>", lambda e, x=d: x.config(bg=YUMUSAK) if not self.cevaplandi else None)
        else:
            satir = tk.Frame(alan, bg=BG); satir.pack(anchor="w")
            self.girdi = _girdi(satir, 32, 13); self.girdi.pack(side="left", ipady=7); self.girdi.focus_set()
            self.girdi.bind("<Return>", lambda e: self.cevapla(self.girdi.get()))
            self.cevap_dugmesi = _buton(satir, "Cevapla", lambda: self.cevapla(self.girdi.get())); self.cevap_dugmesi.pack(side="left", padx=(10, 0), ipady=3)
        self.geri_alani = tk.Frame(sayfa, bg=BG); self.geri_alani.pack(fill="x", pady=(20, 0))

    def cevapla(self, cevap: str) -> None:
        """Cevabı değerlendirir; geri bildirimi ve sonraki soru düğmesini gösterir."""
        if not self.oturum or self.cevaplandi or not cevap.strip(): return
        self.cevaplandi = True
        o, soru, cevap = self.oturum, self.oturum.guncel(), cevap.strip()
        dogru = o.cevapla(cevap)
        k = self.kullanici; self.profil.config(text=f"{k.ad}   ·   Seviye {k.seviye()}   ·   {k.xp} XP   ·   {k.seri} gün seri")
        self.cubuk.place_configure(relwidth=(o.sira + 1) / len(o.sorular))
        if soru.tip == "secim":
            for d, secenek in self.secenek_dugmeleri:
                renk, zemin = (YESIL, YESIL_ACIK) if soru.kontrol(secenek) else (KIRMIZI, KIRMIZI_ACIK) if secenek == cevap else (GRI, YUMUSAK)
                d.config(bg=zemin, fg=renk, activebackground=zemin, activeforeground=renk)
        else:
            self.girdi.config(state="readonly", readonlybackground=YUMUSAK, fg=METIN); self.cevap_dugmesi.config(state="disabled")
        if dogru:
            _yazi(self.geri_alani, f"✔ Doğru!  +{DOGRU_XP} XP", 13, YESIL, kalin=True).pack(anchor="w")
        else:
            _yazi(self.geri_alani, f"✖ Yanlış.  Doğru cevap: {soru.cevap}", 13, KIRMIZI, kalin=True).pack(anchor="w")
        if soru.aciklama:
            _yazi(self.geri_alani, soru.aciklama, 10, GRI, wraplength=780, justify="left").pack(anchor="w", pady=(4, 0))
        son = o.sira == len(o.sorular) - 1
        _buton(self.geri_alani, "Sonucu Gör →" if son else "Sonraki Soru →", self.sonraki).pack(anchor="e", pady=(18, 0))

    def sonraki(self) -> None:
        """Sonraki soruya geçer; ders bittiyse sonucu kaydedip sonuç ekranını açar."""
        if self.oturum.ilerle():
            kayit.kullanici_kaydet(self.kullanici); self.sonuc_ekrani()
        else:
            self.soru_ekrani()

    def sonuc_ekrani(self) -> None:
        """Ders sonucunu yıldız, doğruluk ve kazanılan XP ile gösterir."""
        o = self.oturum; sayfa = self._hazirla("dersler")
        kutu = tk.Frame(sayfa, bg=YUMUSAK, highlightbackground=SINIR, highlightthickness=1); kutu.pack(fill="x", pady=(12, 0))
        ic = tk.Frame(kutu, bg=YUMUSAK); ic.pack(padx=40, pady=34)
        tam = o.dogru == len(o.sorular)
        _yazi(ic, "Mükemmel! Ders tamamlandı." if tam else "Ders tamamlandı!", 21, METIN, YUMUSAK, kalin=True).pack()
        _yazi(ic, o.ders.ad, 12, GRI, YUMUSAK).pack(pady=(2, 14))
        _yazi(ic, "★" * o.sonuc["yildiz"] + "☆" * (3 - o.sonuc["yildiz"]), 36, ALTIN, YUMUSAK).pack()
        _yazi(ic, f"Doğruluk %{o.sonuc['oran']} ({o.dogru}/{len(o.sorular)})   ·   Kazanılan +{o.kazanilan} XP", 12, METIN, YUMUSAK, kalin=True).pack(pady=(10, 24))
        dugmeler = tk.Frame(ic, bg=YUMUSAK); dugmeler.pack()
        _buton(dugmeler, "Tekrar Dene", lambda: self.derse_basla(o.ders), YESIL_ACIK, YESIL).pack(side="left", padx=6)
        _buton(dugmeler, "Derslere Dön", self.dersler_ekrani).pack(side="left", padx=6)

    def sozluk_ekrani(self) -> None:
        """Sözlükte İngilizce veya Türkçe canlı arama yapılmasını sağlar."""
        sayfa = self._hazirla("sozluk", "Sözlük")
        _yazi(sayfa, "İngilizce veya Türkçe yazarak arayın; öğrenilen terimler ✓ ile işaretlenir.", 10, GRI).pack(anchor="w", pady=(0, 10))
        arama = _girdi(sayfa, 40, 11); arama.pack(fill="x", ipady=6, pady=(0, 10)); arama.focus_set()
        metin = _metin(sayfa); metin.pack(fill="both", expand=True)
        def doldur(_olay=None) -> None:
            sonuc = kelime_ara(self.dersler, arama.get()); metin.config(state="normal"); metin.delete("1.0", "end")
            if not sonuc:
                metin.insert("end", "Eşleşen terim bulunamadı.", "gri")
            for kelime, ders_adi in sonuc:
                metin.insert("end", "✓  " if kelime.en in self.kullanici.ogrenilen else "•  ", "yesil")
                metin.insert("end", f"{kelime.en}  ", "baslik"); metin.insert("end", f"—  {kelime.tr}   ({ders_adi})\n", "gri")
                if kelime.ornek:
                    metin.insert("end", f"     {kelime.ornek}\n\n", "gri")
            metin.config(state="disabled")
        arama.bind("<KeyRelease>", doldur); doldur()

    def istatistik_ekrani(self) -> None:
        """XP, seviye, doğruluk ve ders bazlı ilerlemeyi gösterir."""
        sayfa = self._hazirla("istatistik", "İstatistikler"); k = self.kullanici
        terim = sum(len(d.kelimeler) for d in self.dersler)
        oran = round(100 * k.dogru / k.toplam) if k.toplam else 0
        _yazi(sayfa, f"Seviye {k.seviye()}   ·   {k.xp} XP   ·   {k.seri} gün seri   ·   Doğruluk %{oran} ({k.dogru}/{k.toplam})", 13, METIN, kalin=True).pack(anchor="w", pady=(4, 4))
        ray = tk.Frame(sayfa, bg=SINIR, height=7); ray.pack(fill="x", pady=(4, 16))
        tk.Frame(ray, bg=YESIL, height=7).place(relx=0, rely=0, relheight=1, relwidth=(k.xp % 150) / 150)
        _yazi(sayfa, f"Ders ilerlemesi  ·  {len(k.tamamlanan)}/{len(self.dersler)} ders  ·  {len(k.ogrenilen)}/{terim} terim", 12, METIN, kalin=True).pack(anchor="w", pady=(0, 4))
        for ders in self.dersler:
            sonuc = k.tamamlanan.get(ders.id); satir = tk.Frame(sayfa, bg=BG); satir.pack(fill="x", pady=4)
            _yazi(satir, ders.ad, 10, METIN).pack(side="left")
            if sonuc:
                y = int(sonuc["yildiz"])
                _yazi(satir, "★" * y + "☆" * (3 - y) + f"   %{sonuc['oran']}", 10, ALTIN, kalin=True).pack(side="right")
            else:
                _yazi(satir, "Henüz tamamlanmadı", 10, GRI).pack(side="right")
        dugmeler = tk.Frame(sayfa, bg=BG); dugmeler.pack(anchor="w", pady=(18, 0))
        _buton(dugmeler, "Rapor Oluştur", self.rapor_olustur, YESIL_ACIK, YESIL).pack(side="left", padx=(0, 8))
        _buton(dugmeler, "İlerlemeyi Sıfırla", self.sifirla, KIRMIZI_ACIK, KIRMIZI).pack(side="left")

    def rapor_olustur(self) -> None:
        """İlerleme raporunu dosyaya yazar ve sonucu bildirir."""
        yol = kayit.rapor_yaz(self.kullanici, self.dersler)
        messagebox.showinfo("TechLingo", f"Rapor kaydedildi:\n{yol}" if yol else "Rapor oluşturulamadı.", parent=self)

    def sifirla(self) -> None:
        """Onay alarak tüm ilerlemeyi sıfırlar."""
        if messagebox.askyesno("İlerlemeyi Sıfırla", "Tüm ilerlemeniz ve XP'niz silinsin mi?\nBu işlem geri alınamaz.", parent=self):
            kayit.ilerlemeyi_sifirla(); self.oturum = None
            self.kullanici = Kullanici(ad=self.kullanici.ad); kayit.kullanici_kaydet(self.kullanici)
            self.dersler_ekrani()

    def cikis(self) -> None:
        """İlerlemeyi kaydedip pencereyi kapatır."""
        if not self.ilk: kayit.kullanici_kaydet(self.kullanici)
        self.destroy()
