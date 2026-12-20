# TechLingo — Proje Raporu

**Proje adı:** TechLingo — Yapay Zekâ Operatörlüğü için Teknik İngilizce Öğrenme Uygulaması
**Öğrenci:** Hikmet AKMAN — No: 265815031
**Ders:** Programlama 1 — Öğr. Gör. Halil İbrahim BAYAT
**Teslim tarihi:** 21 Aralık 2026
**GitHub:** https://github.com/Hkmtakmn/techlingo

## 1. Problem Tanımı

Yapay zekâ operatörlüğü eğitimi alan öğrenciler; veri etiketleme kılavuzları, model kartları, prompt örnekleri, API dokümanları ve güvenlik politikaları gibi çoğu İngilizce olan teknik metinlerle çalışır. Genel amaçlı İngilizce uygulamaları günlük kelimelere odaklandığı için “dataset, annotation, hallucination, human oversight” gibi alan terimlerini öğretmez. Bu durum, öğrencinin mesleki belgeleri okuyup uygulamasını yavaşlatır.

TechLingo bu problemi, yapay zekâ operatörlüğüne özel 6 kısa ders, 30 soru ve 36 terimden oluşan, Tkinter ile geliştirilmiş beyaz temalı bir masaüstü uygulamasıyla çözer. Girdi; öğrencinin adı, fare/tuşlarla seçtiği ders ve yazdığı cevaplardır. Çıktı; doğru/yanlış geri bildirimi, XP, yıldız, günlük seri, canlı sözlük ve dosyaya kaydedilen ilerleme raporudur. Öğrenci, kendi alanındaki terimleri kısa oturumlarla tekrar ederek kalıcı öğrenme kazanır.

**Kapsam:** Tek kullanıcılı, çevrimdışı, tek pencereli masaüstü Python uygulaması. Kapsam dışı: ses tanıma, yapay zekâ API’si, çok kullanıcılı sunucu ve web/mobil sürüm.

**Yenilik:** (1) Genel İngilizce yerine doğrudan yapay zekâ operatörlüğü görevlerine (veri etiketleme, prompt, ajan, etik) odaklanır. (2) İlerlemeyi JSON’da saklar ve okunabilir bir metin raporu üretir. (3) Ders kilidi, XP, seviye, seri ve yıldız sistemiyle motivasyonu artırır. (4) Bozuk kayıt dosyasını yedekleyip programı çökertmeden devam eder. (5) Konsol yerine gerçek bir masaüstü penceresinde anlık geri bildirim ve canlı arama sunar.

## 2. Kullanılan Teknolojiler

| Teknoloji | Sürüm | Projede kullanımı |
| --- | --- | --- |
| Python | 3.15 | Uygulamanın tamamı; sınıflar, fonksiyonlar, döngüler, koşullar |
| `tkinter` | Standart | Beyaz temalı pencere, çerçeveler, düğmeler, giriş alanları, `messagebox` |
| `dataclasses` | Standart | `Kelime`, `Soru`, `Ders`, `Kullanici` sınıfları |
| `json` | Standart | Ders içeriğini ve ilerlemeyi okuma/yazma |
| `pathlib` | Standart | Platformdan bağımsız dosya yolları |
| `datetime` | Standart | Günlük seri ve rapor tarihi |
| `random` | Standart | Soru ve seçenek sırasını karıştırma (`sample`, `shuffle`) |
| VS Code | — | Kod yazma ve hata ayıklama |
| Git / GitHub | — | Sürüm kontrolü ve herkese açık depo |
| OpenCode (DeepSeek V4.1 Flash) | — | Taslak, arayüz dönüşümü ve düzenleme desteği; tüm kod açıklanabilir |

Harici kütüphane yoktur; `requirements.txt` yalnızca standart kütüphaneyi belirtir. Geliştirme ortamı VS Code, sürüm kontrolü Git/GitHub’dır.

## 3. Algoritma Tanımı

1. Program başlar; `main()` dersleri `data/dersler.json` dosyasından yükler ve kayıtlı kullanıcıyı okur.
2. `Uygulama` penceresi açılır; `data/ilerleme.json` yoksa karşılama ekranı öğrencinin adını ister ve **Başla** ile kaydeder.
3. Üst gezinme çubuğu Dersler, Sözlük, İstatistikler sekmelerini ve profil özetini (ad, seviye, XP, seri) gösterir.
4. Dersler ekranı her dersi kart olarak listeler; önceki ders tamamlanmadıysa sonraki kart **Kilitli** görünür.
5. Açık bir derste `Oturum` sınıfı soruları `random.sample()` ile karıştırır; her soru sırayla çizilir.
6. Çoktan seçmeli soruda seçenekler `random.shuffle()` ile karıştırılır; diğer sorularda giriş alanı ve **Cevapla** düğmesi kullanılır.
7. Cevap, `Soru.kontrol()` ile küçük/büyük harf ve fazla boşluk farkı gözetilmeden karşılaştırılır.
8. Doğru cevap +10 XP kazandırır; `cevapla()` sonrası seçenekler yeşil/kırmızı boyanır, doğru cevap ve açıklama gösterilir. Boş cevap yok sayılır, aynı soruya ikinci kez cevap verilemez.
9. **Sonraki Soru / Sonucu Gör** düğmesi `Oturum.ilerle()` çağırır; ders bitince +25 XP, tüm cevaplar doğruysa +10 XP bonus eklenir.
10. Doğruluk oranı hesaplanır: %100 → 3 yıldız, %70 ve üzeri → 2 yıldız, altı → 1 yıldız. Eski yıldızdan düşük sonuç kaydı düşürmez (`max()`).
11. Dersin kelimeleri öğrenilenlere eklenir, günlük seri son çalışma tarihine göre güncellenir ve ilerleme JSON’a yazılır.
12. Sonuç ekranı yıldızı, doğruluğu ve kazanılan XP’yi gösterir; **Tekrar Dene** veya **Derslere Dön** sunar.
13. Sözlük ekranında her tuş bırakılışında `kelime_ara()` İngilizce ve Türkçe metinde canlı arama yapar; öğrenilen terimler ✓ ile işaretlenir.
14. İstatistikler ekranı seviye, XP, seri, doğruluk, ders ve terim ilerlemesini gösterir. **Rapor Oluştur** `data/ilerleme_raporu.txt` dosyasını yazar; **İlerlemeyi Sıfırla** onay alıp dosyayı siler ve yeni kullanıcı başlatır.
15. **Çıkış** veya pencereyi kapatma ilerlemeyi kaydeder ve pencereyi kapatır; karşılama ekranında kapatmak dosya oluşturmaz.

## 4. Sözde Kod

```text
BAŞLA
  dersler ← DERSLERI_YUKLE("data/dersler.json")
  kullanici ← ILERLEMEYI_OKU() veya YENI_KULLANICI()
  EĞER ilerleme dosyası yok İSE GIRIS_EKRANI_GOSTER()   // ad al, kaydet
  DERSLER_EKRANI_GOSTER(dersler, kullanici)
  DÖNGÜ (pencere açık oldukça, olaylarla)
      Ders karta tıklandı İSE
          EĞER kilitli DEĞİL İSE
              oturum ← YENI_OTURUM(ders, kullanici)   // soruları karıştır
              SORU_EKRANI_GOSTER(oturum)
      Sözlük sekmesi İSE SOZLUK_EKRANI_GOSTER()
      İstatistik sekmesi İSE ISTATISTIK_EKRANI_GOSTER()
      Çıkış İSE ILERLEMEYI_KAYDET(kullanici); pencereyi kapat
  DÖNGÜ SONU
BİTİR

FONKSİYON CEVAPLA(cevap):
  EĞER cevaplanmadı VE cevap boş değil İSE
      cevaplandi ← Doğru
      doğru ← oturum.cevapla(cevap)        // doğruysa +10 XP
      Seçenekleri / girişi kilitle, geri bildirimi göster
      "Sonraki Soru" veya "Sonucu Gör" düğmesini göster

FONKSİYON SONRAKI():
  EĞER oturum.ilerle() bitti İSE         // +25 XP (+10 mükemmel)
      ILERLEMEYI_KAYDET(kullanici)
      SONUC_EKRANI_GOSTER(oturum)
  DEĞİLSE SORU_EKRANI_GOSTER(oturum)
```

## 5. Akış Diyagramı

Ana akış aşağıdadır. Diyagramın Mermaid kaynağı `docs/akis_diyagrami.md`, PNG çıktısı `docs/ekranlar/akis_diyagrami.png` dosyasındadır.

```mermaid
flowchart TD
    A([Başla]) --> B[Dersleri JSON'dan yükle]
    B --> C{Kayıtlı ilerleme var mı?}
    C -- Hayır --> D[Karşılama ekranı: ad gir]
    C -- Evet --> E[İlerlemeyi yükle]
    D --> F[Tkinter penceresi: Dersler]
    E --> F
    F --> G{Üst çubuktan seçim}
    G -- Dersler --> H{Ders açık mı?}
    H -- Hayır --> F
    H -- Evet --> I[Oturum başlat: soruları karıştır]
    I --> J[Soru ekranı: soru + seçenek/giriş]
    J --> K{Cevap doğru mu?}
    K -- Evet --> L[+10 XP / yeşil geri bildirim]
    K -- Hayır --> M[Kırmızı geri bildirim + doğru cevap]
    L --> N{Soru kaldı mı?}
    M --> N
    N -- Evet --> J
    N -- Hayır --> O[Yıldız, bonus ve seriyi hesapla]
    O --> P[İlerlemeyi kaydet]
    P --> Q[Sonuç ekranı]
    Q --> F
    G -- Sözlük --> R[Canlı arama<br/>TR/EN]
    G -- İstatistikler --> S[Özet + Rapor / Sıfırla]
    G -- Çıkış --> T([Bitir])
    R --> G
    S --> G
```

## 6. UML Sınıf Diyagramı

Diyagramın Mermaid kaynağı `docs/uml.md`, PNG çıktısı `docs/ekranlar/uml.png` dosyasındadır. `Kelime` ve `Soru`, `Ders` tarafından bileşim (composition) ile tutulur. `Kullanici`; tamamlanan dersleri ve öğrenilen terimleri saklar, ders sonucunu `ders_tamamla()` metoduyla kaydeder. `Oturum`, bir dersin karıştırılmış soru sırasını ve anlık puanını yönetir. `Uygulama`, `tk.Tk` sınıfından kalıtımla tüm ekranları ve üst çubuğu yönetir; dosya işlerini `kayit`, içerik işlerini `icerik` modülleri üzerinden yapar.

```mermaid
classDiagram
    class Kelime {
        +str en
        +str tr
        +str ornek
    }
    class Soru {
        +str tip
        +str metin
        +str cevap
        +list~str~ secenekler
        +str aciklama
        +str ipucu
        +kontrol(girdi: str) bool
    }
    class Ders {
        +str id
        +str ad
        +str aciklama
        +list~Kelime~ kelimeler
        +list~Soru~ sorular
    }
    class Kullanici {
        +str ad
        +int xp
        +int seri
        +str son_tarih
        +dict tamamlanan
        +set~str~ ogrenilen
        +int dogru
        +int toplam
        +seviye() int
        +xp_ekle(miktar: int) None
        +seri_guncelle() None
        +ders_tamamla(ders: Ders, dogru: int, toplam: int) dict
        +sozlukten(veri: dict) Kullanici
    }
    class Oturum {
        +Ders ders
        +Kullanici kullanici
        +list~Soru~ sorular
        +int sira
        +int dogru
        +int kazanilan
        +dict sonuc
        +guncel() Soru
        +secenekler() list~str~
        +cevapla(cevap: str) bool
        +ilerle() bool
    }
    class Uygulama {
        +list~Ders~ dersler
        +Kullanici kullanici
        +Oturum oturum
        +bool cevaplandi
        +_hazirla(anahtar: str, baslik: str) Frame
        +giris_ekrani() None
        +dersler_ekrani() None
        +derse_basla(ders: Ders) None
        +soru_ekrani() None
        +cevapla(cevap: str) None
        +sonraki() None
        +sonuc_ekrani() None
        +sozluk_ekrani() None
        +istatistik_ekrani() None
        +rapor_olustur() None
        +sifirla() None
        +cikis() None
    }
    Ders "1" o-- "many" Kelime : içerir
    Ders "1" o-- "many" Soru : içerir
    Kullanici "1" --> "many" Ders : tamamlar
    Oturum "1" --> "1" Ders : çalışır
    Oturum "1" --> "1" Kullanici : puanlar
    Uygulama ..> Oturum : oluşturur
    Uygulama ..> Kullanici : yönetir
    Uygulama ..> Ders : listeler
```

## 7. Görev Dağılımı

| Üye | Sorumlu olduğu bölüm / modül | Kullandığı teknoloji ve yapılar |
| --- | --- | --- |
| Hikmet AKMAN (tek kişi) | `main.py`: başlangıç, veri yükleme, pencereyi başlatma | Python, fonksiyon, modül import, `if __name__` |
| Hikmet AKMAN | `src/modeller.py`: veri modelleri ve iş kuralları | `dataclass`, sınıf, metot, `set`, `dict`, `datetime` |
| Hikmet AKMAN | `src/icerik.py`: JSON okuma ve sözlük araması | `json`, `pathlib`, liste üreteci, `try/except` |
| Hikmet AKMAN | `src/kayit.py`: kayıt, rapor ve sıfırlama | Dosya okuma/yazma, `json`, `pathlib`, `try/except` |
| Hikmet AKMAN | `src/arayuz.py`: Tkinter ekranları, gezinme, geri bildirim | Sınıf, kalıtım, iç içe fonksiyon, olay bağlama, `messagebox` |
| Hikmet AKMAN | `src/motor.py`: ders oturumu ve puanlama | `Oturum` sınıfı, `random.sample`, `random.shuffle`, koşul |
| Hikmet AKMAN | `data/dersler.json`, dokümantasyon, diyagramlar | JSON, Markdown, Mermaid, PDF/PPTX |

## 8. Sonuç

Uygulama, 6 ders ve 30 soruyla yapay zekâ operatörlüğüne özel teknik İngilizce pratiği sunar. Öğrenci; beyaz temalı masaüstü penceresinde ders seçebilir, cevaplarına anında geri bildirim alabilir, XP ve yıldız kazanabilir, sözlükte yazarak arama yapabilir, ilerlemesini dosyada saklayabilir ve rapor oluşturabilir. Kaynak kod 7 Python dosyasında toplam **952 satırdır** (yorumlar ve boş satırlar dahil; veri dosyaları ve README hariç) ve yönergenin **1000 satır** sınırının altındadır. Kod PEP 8 biçimine uygundur; her modül ve fonksiyonda docstring bulunur.

**Karşılaşılan zorluklar:** (1) Öğretmenin geri bildirimi üzerine konsol arayüzü tamamen Tkinter tabanlı masaüstü arayüzüne dönüştürüldü; iş mantığı (`modeller.py`, `icerik.py`, `kayit.py`) modüllere ayrıldı, `motor.py` arayüzden bağımsız `Oturum` sınıfına taşındı. (2) Satır sınırı ve okunabilirlik birlikte gözetildi: noktalı virgüllü sıkıştırılmış satırlar kaldırıldı, tekrar eden çerçeve, yıldız ve profil kodları `_cerceve()`, `_yildizlar()`, `_hazirla()` yardımcılarıyla ortaklaştırıldı; `pycodestyle` sıfır uyarıya indirildi ve toplam 952 satırla 1000 satır sınırının altında kalındı. (3) Cevap karşılaştırmasında büyük/küçük harf ve fazla boşluk sorunu normalize edilerek çözüldü. (4) Bozuk JSON dosyasının programı çökertmemesi için yedekleme ve `try/except` eklendi. (5) Çoktan seçmeli sorularda cevap sonrası düğmelerin kilitlenip renklendirilmesi ve boş cevabın yok sayılması `cevaplandi` bayrağıyla sağlandı.

**Geliştirme önerileri:** Telaffuz için metin-konuşma, yanlış cevapların tekrar sorulması, CSV dışa aktarma, öğretmen paneli, karanlık tema ve daha fazla ünite.

**Ekran görüntüleri:** `docs/ekranlar/` klasöründedir.
