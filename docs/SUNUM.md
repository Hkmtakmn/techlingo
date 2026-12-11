# TechLingo — Sunum Metni (10–15 dakika)

> Toplam süre hedefi: **12 dakika anlatım + 3 dakika canlı demo**. Slaytlar 11 tanedir.
> Sunumdan önce `python main.py` çalıştırılıp demo provası yapılmalıdır.
> Yedek: `docs/ekranlar/` içindeki görüntüler ve `docs/TechLingo_Sunum.pptx`.

## Slayt 1 — Kapak (30 sn)

**TechLingo: Yapay Zekâ Operatörlüğü için Teknik İngilizce Öğrenme Uygulaması**

- Hikmet AKMAN — Programlama 1 dönem sonu projesi
- Python 3.15 · Konsol uygulaması · GitHub: `github.com/Hkmtakmn/techlingo`
- Tek cümle: “Meslek alanıma özel İngilizceyi, her gün 5 dakikada tekrar etmemi sağlayan bir Python uygulaması geliştirdim.”

## Slayt 2 — Problem (1,5 dk)

**Hangi problem, kimi ilgilendiriyor?**

- Yapay zekâ operatörü adayları; veri etiketleme kılavuzu, model kartı, prompt ve API dokümanı gibi **İngilizce teknik metinler** okur.
- Genel İngilizce uygulamaları “dataset, annotation, hallucination, human oversight” gibi terimleri öğretmez.
- Sonuç: belgeleri anlamak yavaşlar, hata riski artar, mesleki özgüven düşer.

**Mevcut durumda neden sorun?** Öğrenci ya sözlükten tek tek kelime bakar ya da anlamadan geçer; kalıcı öğrenme olmaz.

## Slayt 3 — Çözüm ve Kapsam (1,5 dk)

**TechLingo ne yapıyor?**

- 6 ders, 30 soru, 36 terim: Yapay Zekâ Temelleri, Veri ve Model, Prompt ve LLM, Ajanlar, Veri Etiketleme, Güvenlik ve Etik.
- 5 soru tipi: çoktan seçmeli, yazma, boşluk doldurma, TR→EN, EN→TR.
- XP, seviye, günlük seri, 3 yıldız, ders kilidi.
- Sözlük, istatistik, JSON kayıt ve metin raporu.

**Kapsam:** Tek kullanıcı, çevrimdışı, konsol. **Kapsam dışı:** ses tanıma, yapay zekâ API’si, çok kullanıcılı sunucu, grafik arayüz.

**Yenilik:** Alan odaklı içerik + dosyaya kayıtlı ilerleme + bozuk kayıtta güvenli devam.

## Slayt 4 — Özellikler ve Ekranlar (1 dk)

Ekran görüntülerini göster:

- Ana menü: profil, XP, seri, ders/terim ilerlemesi.
- Ders ekranı: soru, ilerleme çubuğu, ipucu, anında geri bildirim.
- Sonuç: doğruluk, yıldız, kazanılan XP.
- İstatistik: seviye, doğruluk, ders bazlı yıldızlar.
- Sözlük: İngilizce/Türkçe arama, öğrenilen terimlerde ✓.

## Slayt 5 — Kullanılan Teknolojiler (1 dk)

| Teknoloji | Ne için? |
| --- | --- |
| Python 3.15 | Tüm uygulama; sınıf, fonksiyon, döngü, koşul |
| `dataclasses` | Kelime, Soru, Ders, Kullanici sınıfları |
| `json` | Ders içeriği ve ilerleme dosyası |
| `pathlib` | Platformdan bağımsız dosya yolu |
| `datetime` | Günlük seri ve rapor tarihi |
| `random` | Soru/seçenek karıştırma |
| Git / GitHub | Sürüm kontrolü, herkese açık depo |
| VS Code | Geliştirme ortamı |
| OpenCode (DeepSeek V4.1 Flash) | Taslak/düzenleme desteği; her satır açıklanabilir |

**Vurgu:** Harici kütüphane yok; `requirements.txt` yalnızca standart kütüphaneyi belirtir.

## Slayt 6 — Mimari (1,5 dk)

```text
main.py  →  menü ve akış
   ├── src/icerik.py   →  JSON'dan dersleri okur, sözlük arar
   ├── src/modeller.py →  Kelime, Soru, Ders, Kullanici
   ├── src/arayuz.py   →  menü, soru, renk, doğrulama
   ├── src/motor.py    →  ders oturumu ve puanlama
   └── src/kayit.py    →  ilerleme, rapor, sıfırlama
          └── data/dersler.json, data/ilerleme.json
```

**Tek sorumluluk:** Her modül tek bir konudan sorumlu. `main.py` yalnızca akışı yönetir; iş kuralları modellerde, dosya işlemleri `kayit.py`’de, ekranlar `arayuz.py`’dedir.

## Slayt 7 — Algoritma ve Akış (1,5 dk)

1. Dersleri JSON’dan yükle.
2. İlerlemeyi oku; yoksa ad sor.
3. Menüyü göster ve 0–5 arası doğrulanmış seçim al.
4. Ders seç → kilidi kontrol et → soruları karıştır.
5. Cevabı normalize et ve karşılaştır.
6. Doğruysa +10 XP; değilse doğru cevabı göster.
7. Ders sonunda yıldız, bonus ve seriyi hesapla.
8. İlerlemeyi kaydet; menüye dön.

Akış diyagramını göster: `docs/ekranlar/akis_diyagrami.png`.

## Slayt 8 — UML Sınıf Diyagramı (1 dk)

- `Kelime`: `en`, `tr`, `ornek`.
- `Soru`: `tip`, `metin`, `cevap`, `secenekler`, `kontrol()`.
- `Ders`: `id`, `ad`, `aciklama`, `kelimeler`, `sorular`.
- `Kullanici`: `xp`, `seri`, `tamamlanan`, `ogrenilen`, `seviye()`, `xp_ekle()`, `ders_tamamla()`.

İlişkiler: `Ders` 1—N `Kelime`, `Ders` 1—N `Soru`, `Kullanici` 1—N `Ders` tamamlar.

## Slayt 9 — Koddan Kısa Parçalar (1,5 dk)

**Cevap kontrolü (harf/boşluk toleransı):**

```python
def kontrol(self, girdi: str) -> bool:
    return " ".join(girdi.lower().split()) == " ".join(self.cevap.lower().split())
```

**Ders sonucu ve yıldız:**

```python
oran = round(100 * dogru / toplam) if toplam else 0
yildiz = 3 if oran == 100 else 2 if oran >= 70 else 1
```

**Bozuk dosyada güvenli devam:**

```python
except (OSError, ValueError, TypeError, KeyError, AttributeError) as hata:
    yedek = ILERLEME_DOSYASI.with_suffix(".bozuk.json")
    ILERLEME_DOSYASI.replace(yedek)
    return Kullanici()
```

**Vurgu:** Kod 473 satır; 500 satırlık öz sınırın altında.

## Slayt 10 — Canlı Demo (3 dk)

Demo sırası:

1. `cd techlingo` → `python main.py`
2. Ad gir → ana menü.
3. `1` → ilk ders → bir soruyu bilerek doğru, birini yanlış cevapla.
4. Sonuç ekranında yıldız ve XP’yi göster.
5. `2` → sözlükte “data” ara.
6. `3` → istatistikleri göster.
7. `4` → rapor dosyasını aç (`data/ilerleme_raporu.txt`).
8. `0` → çık; tekrar açıp ilerlemenin korunduğunu göster.

**Yedek plan:** Demo aksarsa `docs/ekranlar/` görüntülerini ve `docs/TechLingo_Sunum.pptx` dosyasını kullan.

## Slayt 11 — Sonuç ve Gelecek (1 dk)

- Öğrenci, alanına özel 36 terimi kısa oturumlarla tekrar edebiliyor.
- İlerleme kalıcı; rapor dosyasıyla öğretmene kanıt sunulabiliyor.
- **Zorluklar:** Türkçe karakter/UTF-8, cevap normalizasyonu, bozuk JSON, 500 satır sınırı.
- **Gelecek:** Tkinter arayüz, telaffuz (TTS), yanlış cevap tekrarı, CSV dışa aktarma, öğretmen paneli.
- GitHub: `github.com/Hkmtakmn/techlingo`

**Kapanış:** “Sorularınızı alabilirim.”

---

## Olası Sorular ve Kısa Cevaplar

**1. Neden konsol, neden web değil?**
Yönerge Python istiyor; konsol uygulaması harici kütüphane ve tarayıcı gerektirmeden her bilgisayarda çalışır, 500 satır sınırında tutulabilir.

**2. Veriyi neden JSON’da tuttunuz?**
Ders içeriği kod değildir; JSON sayesinde yeni ders eklemek kodu değiştirmeden mümkündür. Yönergeye göre veri dosyaları satır sınırına dahil değildir.

**3. İlerleme nerede saklanıyor?**
`data/ilerleme.json`. `asdict()` ile sözlüğe çevrilir, `json.dump()` ile yazılır. Dosya bozuksa `.bozuk.json` olarak yedeklenir ve yeni kullanıcı başlatılır.

**4. Yıldız nasıl hesaplanıyor?**
%100 → 3, %70 ve üzeri → 2, altı → 1 yıldız. Eski yıldızdan düşük sonuç yeni kaydı düşürmez; `max()` kullanılır.

**5. Kilit sistemi nasıl çalışıyor?**
`kilitli()` fonksiyonu, bir önceki dersin `tamamlanan` sözlüğünde olup olmadığına bakar. İlk ders her zaman açıktır.

**6. Cevap kontrolünde neden normalize ediyorsunuz?**
Kullanıcı “Artificial  Intelligence” veya “ARTIFICIAL INTELLIGENCE” yazabilir. `lower()` ve `split()` ile fazla boşluk ve harf farkı kaldırılır.

**7. Hata yönetimi nerede?**
Dosya okuma/yazma `try/except` ile sarılıdır; menü girişleri `secim_al()` ile doğrulanır; boş cevap `metin_al()` ile tekrar sorulur.

**8. Sınıf kullanımı nerede?**
`modeller.py` içinde dört `dataclass` var. `Kullanici` sınıfı XP, seviye, seri ve ders tamamlama iş kurallarını taşır.

**9. Kod neden 473 satır?**
Modüller ayrıldı, tekrar eden ekranlar fonksiyonlaştırıldı, veri JSON’a taşındı. Yönergenin 1000 satır sınırının altında; kendi hedefim olan 500 satırın da altında.

**10. Yapay zekâ kullandınız mı?**
Evet, taslak ve düzenleme için OpenCode kullanıldı; raporda belirtildi. Kodun her modülünü ve fonksiyonunu açıklayabilirim.
