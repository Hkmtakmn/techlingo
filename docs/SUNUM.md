# TechLingo — Sunum Metni (10–15 dakika)

> Toplam süre hedefi: **12 dakika anlatım + 3 dakika canlı demo**. Slaytlar 11 tanedir.
> Sunumdan önce `python main.py` çalıştırılıp demo provası yapılmalıdır.
> Yedek: `docs/ekranlar/` içindeki görüntüler ve `docs/TechLingo_Sunum.pptx`.

## Slayt 1 — Kapak (30 sn)

**TechLingo: Yapay Zekâ Operatörlüğü için Teknik İngilizce Öğrenme Uygulaması**

- Hikmet AKMAN — Programlama 1 dönem sonu projesi
- Python 3.15 · Tkinter masaüstü uygulaması · GitHub: `github.com/Hkmtakmn/techlingo`
- Tek cümle: “Meslek alanıma özel İngilizceyi, her gün 5 dakikada tekrar etmemi sağlayan bir Python uygulaması geliştirdim.”

## Slayt 2 — Problem (1,5 dk)

**Hangi problem, kimi ilgilendiriyor?**

- Yapay zekâ operatörü adayları; veri etiketleme kılavuzu, model kartı, prompt ve API dokümanı gibi **İngilizce teknik metinler** okur.
- Genel İngilizce uygulamaları “dataset, annotation, hallucination, human oversight” gibi terimleri öğretmez.
- Sonuç: belgeleri anlamak yavaşlar, hata riski artar, mesleki özgüven düşer.

**Mevcut durumda neden sorun?** Öğrenci ya sözlükten tek tek kelime bakar ya da anlamadan geçer; kalıcı öğrenme olmaz.

## Slayt 3 — Çözüm ve Kapsam (1,5 dk)

**TechLingo ne yapıyor?**

- 6 ders, 30 soru, 36 terim: Yapay Zeka Temelleri, Veri ve Model, Prompt ve LLM, Ajanlar ve Otomasyon, Veri Etiketleme, Güvenlik ve Etik.
- 3 soru tipi: çoktan seçmeli (EN→TR ve TR→EN), boşluk doldurma, yazma.
- XP, seviye, günlük seri, 3 yıldız, ders kilidi.
- Beyaz temalı masaüstü arayüzü, canlı sözlük, istatistik ekranı, JSON kayıt ve metin raporu.

**Kapsam:** Tek kullanıcı, çevrimdışı, Tkinter masaüstü. **Kapsam dışı:** ses tanıma, yapay zekâ API’si, çok kullanıcılı sunucu, web sürümü.

**Yenilik:** Alan odaklı içerik + dosyaya kayıtlı ilerleme + bozuk kayıtta güvenli devam + gerçek masaüstü arayüzü.

## Slayt 4 — Özellikler ve Ekranlar (1 dk)

Ekran görüntülerini göster:

- **Dersler:** üst çubuk (Dersler / Sözlük / İstatistikler), profil özeti ve ders kartları; kilitli dersler “Kilitli” görünür.
- **Soru ekranı:** soru tipi etiketi, ilerleme çubuğu, ipucu, seçenekler veya giriş alanı; cevaptan sonra yeşil/kırmızı geri bildirim ve açıklama.
- **Sonuç:** başlık, yıldız, doğruluk oranı ve kazanılan XP; Tekrar Dene / Derslere Dön.
- **Sözlük:** yazdıkça canlı arama; öğrenilen terimler ✓ ile işaretlenir.
- **İstatistikler:** seviye, XP, seri, doğruluk, ders ve terim ilerlemesi; Rapor Oluştur ve İlerlemeyi Sıfırla düğmeleri.

## Slayt 5 — Kullanılan Teknolojiler (1 dk)

| Teknoloji | Ne için? |
| --- | --- |
| Python 3.15 | Tüm uygulama; sınıf, fonksiyon, döngü, koşul |
| `tkinter` | Pencere, çerçeve, düğme, giriş alanı, `messagebox` |
| `dataclasses` | Kelime, Soru, Ders, Kullanici sınıfları |
| `json` | Ders içeriği ve ilerleme dosyası |
| `pathlib` | Platformdan bağımsız dosya yolu |
| `datetime` | Günlük seri ve rapor tarihi |
| `random` | Soru/seçenek karıştırma (`sample`, `shuffle`) |
| Git / GitHub | Sürüm kontrolü, herkese açık depo |
| VS Code | Geliştirme ortamı |
| OpenCode (DeepSeek V4.1 Flash) | Taslak/düzenleme desteği; her satır açıklanabilir |

**Vurgu:** Harici kütüphane yok; `tkinter` Python ile birlikte gelir, `requirements.txt` yalnızca standart kütüphaneyi belirtir.

## Slayt 6 — Mimari (1,5 dk)

```text
main.py  →  veriyi yükler, Uygulama penceresini açar
   ├── src/arayuz.py   →  Uygulama(tk.Tk): ekranlar, üst çubuk, düğmeler
   ├── src/motor.py    →  Oturum: soru sırası, cevap, XP
   ├── src/modeller.py →  Kelime, Soru, Ders, Kullanici
   ├── src/icerik.py   →  JSON'dan dersleri okur, sözlük arar
   └── src/kayit.py    →  ilerleme, rapor, sıfırlama
          └── data/dersler.json, data/ilerleme.json
```

**Tek sorumluluk:** Her modül tek bir konudan sorumlu. `main.py` yalnızca başlatır; iş kuralları modellerde, oturum mantığı `motor.py`’de, dosya işlemleri `kayit.py`’de, ekranlar `arayuz.py`’dedir. `motor.py` Tkinter’dan bağımsız olduğu için arayüz değişse bile aynı kalır.

## Slayt 7 — Algoritma ve Akış (1,5 dk)

1. Dersleri JSON’dan yükle; kayıtlı kullanıcıyı oku.
2. İlerleme yoksa karşılama ekranında ad sor; yoksa Dersler ekranını aç.
3. Ders kartında kilit kontrolü yap; açıksa `Oturum` başlat (sorular karıştırılır).
4. Soruyu çiz: seçenekler karıştırılmış düğmeler ya da giriş alanı.
5. Cevabı normalize et ve karşılaştır; doğruysa +10 XP, değilse doğru cevabı göster.
6. Ders sonunda +25 XP (mükemmelde +10 XP), yıldız ve seriyi hesapla.
7. İlerlemeyi kaydet; sonuç ekranını göster.
8. Üst çubuktan Sözlük, İstatistikler veya Çıkış’a geç.

Akış diyagramını göster: `docs/ekranlar/akis_diyagrami.png`.

## Slayt 8 — UML Sınıf Diyagramı (1 dk)

- `Kelime`: `en`, `tr`, `ornek`.
- `Soru`: `tip`, `metin`, `cevap`, `secenekler`, `kontrol()`.
- `Ders`: `id`, `ad`, `aciklama`, `kelimeler`, `sorular`.
- `Kullanici`: `xp`, `seri`, `tamamlanan`, `ogrenilen`, `seviye()`, `xp_ekle()`, `ders_tamamla()`.
- `Oturum`: `guncel()`, `secenekler()`, `cevapla()`, `ilerle()`.
- `Uygulama`: `tk.Tk`’dan kalıtım; ekran metotları ve `_hazirla()`.

İlişkiler: `Ders` 1—N `Kelime`, `Ders` 1—N `Soru`, `Kullanici` 1—N `Ders` tamamlar, `Oturum` bir derse ve kullanıcıya bağlıdır, `Uygulama` oturumu oluşturur.

## Slayt 9 — Koddan Kısa Parçalar (1,5 dk)

**Cevap kontrolü (harf/boşluk toleransı):**

```python
def kontrol(self, girdi: str) -> bool:
    duzenli_girdi = " ".join(girdi.lower().split())
    duzenli_cevap = " ".join(self.cevap.lower().split())
    return duzenli_girdi == duzenli_cevap
```

**Ders sonucu ve yıldız:**

```python
oran = round(100 * dogru / toplam) if toplam else 0
if oran == 100:
    yildiz = 3
elif oran >= 70:
    yildiz = 2
else:
    yildiz = 1
```

**Oturum: cevap ve puanlama:**

```python
def cevapla(self, cevap: str) -> bool:
    if self.guncel().kontrol(cevap):
        self.dogru += 1
        self.kullanici.xp_ekle(DOGRU_XP)
        self.kazanilan += DOGRU_XP
        return True
    return False
```

**Bozuk dosyada güvenli devam (`kayit.py`):**

```python
except (OSError, ValueError, TypeError, KeyError, AttributeError) as hata:
    yedek = ILERLEME_DOSYASI.with_suffix(".bozuk.json")
    try:
        ILERLEME_DOSYASI.replace(yedek)
        yedek_bilgisi = f"Yedek: {yedek.name}"
    except OSError:
        yedek_bilgisi = "Dosya yedeklenemedi."
    print(f"Uyarı: İlerleme okunamadı ({hata}). {yedek_bilgisi}")
    return Kullanici()
```

**Vurgu:** Kod 952 satır; yönergenin 1000 satır sınırının altında ve PEP 8 denetimi sıfır uyarı.

## Slayt 10 — Canlı Demo (3 dk)

Demo sırası:

1. `cd techlingo` → `python main.py`
2. Adı gir → **Başla** → Dersler ekranı.
3. İlk derse **Başla** → bir soruyu bilerek doğru, birini yanlış cevapla; yeşil/kırmızı geri bildirimi ve açıklamayı göster.
4. Sonuç ekranında yıldız ve kazanılan XP’yi göster.
5. Üst çubuktan **Sözlük** → “data” veya “veri” yaz; canlı aramayı ve ✓ işaretini göster.
6. **İstatistikler** → seviye, doğruluk ve ders ilerlemesini göster.
7. **Rapor Oluştur** → bilgi penceresi → `data/ilerleme_raporu.txt` dosyasını aç.
8. **Çıkış** → tekrar açıp ilerlemenin korunduğunu göster.

**Yedek plan:** Demo aksarsa `docs/ekranlar/` görüntülerini ve `docs/TechLingo_Sunum.pptx` dosyasını kullan.

## Slayt 11 — Sonuç ve Gelecek (1 dk)

- Öğrenci, alanına özel 36 terimi kısa oturumlarla tekrar edebiliyor.
- Beyaz temalı masaüstü arayüzü sayesinde uygulama gerçek bir program gibi görünüp kullanılıyor.
- İlerleme kalıcı; rapor dosyasıyla öğretmene kanıt sunulabiliyor.
- **Zorluklar:** Konsoldan Tkinter’a geçiş, okunabilir kodu 1000 satır sınırının altında tutmak, cevap normalizasyonu, bozuk JSON.
- **Gelecek:** Telaffuz (TTS), yanlış cevap tekrarı, CSV dışa aktarma, öğretmen paneli, karanlık tema.
- GitHub: `github.com/Hkmtakmn/techlingo`

**Kapanış:** “Sorularınızı alabilirim.”

---

## Olası Sorular ve Kısa Cevaplar

**1. Neden Tkinter, neden konsol veya web değil?**
Öğretmenin geri bildirimiyle konsol arayüzü bırakıldı. Tkinter Python’ın standart kütüphanesinde gelir; harici kütüphane, tarayıcı veya sunucu gerektirmez, her Windows bilgisayarda çift tıkla açılır ve 1000 satır sınırının altında kalır.

**2. Veriyi neden JSON’da tuttunuz?**
Ders içeriği kod değildir; JSON sayesinde yeni ders eklemek kodu değiştirmeden mümkündür. Yönergeye göre veri dosyaları satır sınırına dahil değildir.

**3. İlerleme nerede saklanıyor?**
`data/ilerleme.json`. `asdict()` ile sözlüğe çevrilir, `write_text()` ile yazılır. Dosya bozuksa `.bozuk.json` olarak yedeklenir ve yeni kullanıcı başlatılır. Çıkışta ve ders bitişinde otomatik kaydedilir.

**4. Yıldız nasıl hesaplanıyor?**
%100 → 3, %70 ve üzeri → 2, altı → 1 yıldız. Eski yıldızdan düşük sonuç yeni kaydı düşürmez; `max()` kullanılır.

**5. Kilit sistemi nasıl çalışıyor?**
`dersler_ekrani()` ve `derse_basla()` bir önceki dersin `tamamlanan` sözlüğünde olup olmadığına bakar; öyleyse sonraki ders “Kilitli” görünür ve başlatılamaz. İlk ders her zaman açıktır.

**6. Cevap kontrolünde neden normalize ediyorsunuz?**
Kullanıcı “Artificial  Intelligence” veya “ARTIFICIAL INTELLIGENCE” yazabilir. `lower()` ve `split()` ile fazla boşluk ve harf farkı kaldırılır.

**7. Hata yönetimi nerede?**
Dosya okuma/yazma `try/except` ile sarılıdır; boş cevap `cevapla()` içinde yok sayılır; çoktan seçmeli soruda `cevaplandi` bayrağı ikinci cevabı engeller; sıfırlama öncesi onay istenir.

**8. Sınıf kullanımı nerede?**
`modeller.py` içinde dört `dataclass` var. `motor.py`’de `Oturum`, `arayuz.py`’de `tk.Tk`’dan türeyen `Uygulama` sınıfı vardır. `Kullanici` sınıfı XP, seviye, seri ve ders tamamlama iş kurallarını taşır.

**9. Kod neden 952 satır?**
Kaynak kod 7 dosyada yorum ve boş satırlarla birlikte 952 satırdır; veri JSON’da tutuldu, iş mantığı ayrı modüllere ayrıldı, ekranlarda ortak çerçeve, yıldız ve profil kodları `_cerceve()`, `_yildizlar()` gibi yardımcılarla tekrar etmeden yazıldı. Kod PEP 8’e uygundur ve yönergenin 1000 satır sınırının altındadır.

**10. Yapay zekâ kullandınız mı?**
Evet, taslak, arayüz dönüşümü ve düzenleme için OpenCode (DeepSeek V4.1 Flash) kullanıldı; raporda belirtildi. Kodun her modülünü ve fonksiyonunu açıklayabilirim.

**11. Arayüz neden beyaz?**
Öğretmenin “konsol gibi değil, daha gerçekçi” geri bildirimi üzerine beyaz zemin, açık gri kartlar, yeşil vurgu ve Segoe UI yazı tipiyle sade bir masaüstü görünümü seçildi.
