# TechLingo — Proje Raporu

**Proje adı:** TechLingo — Yapay Zekâ Operatörlüğü için Teknik İngilizce Öğrenme Uygulaması
**Öğrenci:** Hikmet AKMAN — No: 265815031
**Ders:** Programlama 1 — Öğr. Gör. Halil İbrahim BAYAT
**Teslim tarihi:** 21 Aralık 2026
**GitHub:** https://github.com/Hkmtakmn/techlingo

## 1. Problem Tanımı

Yapay zekâ operatörlüğü eğitimi alan öğrenciler; veri etiketleme kılavuzları, model kartları, prompt örnekleri, API dokümanları ve güvenlik politikaları gibi çoğu İngilizce olan teknik metinlerle çalışır. Genel amaçlı İngilizce uygulamaları günlük kelimelere odaklandığı için “dataset, annotation, hallucination, human oversight” gibi alan terimlerini öğretmez. Bu durum, öğrencinin mesleki belgeleri okuyup uygulamasını yavaşlatır.

TechLingo bu problemi, yapay zekâ operatörlüğüne özel 6 kısa ders, 30 soru ve 36 terimden oluşan bir konsol uygulamasıyla çözer. Girdi; öğrencinin adı, menü seçimi ve soru cevaplarıdır. Çıktı; doğru/yanlış geri bildirimi, XP, yıldız, günlük seri, sözlük ve dosyaya kaydedilen ilerleme raporudur. Öğrenci, kendi alanındaki terimleri kısa oturumlarla tekrar ederek kalıcı öğrenme kazanır.

**Kapsam:** Tek kullanıcılı, çevrimdışı, konsol tabanlı Python uygulaması. Kapsam dışı: ses tanıma, yapay zekâ API’si, çok kullanıcılı sunucu ve grafik arayüz.

**Yenilik:** (1) Genel İngilizce yerine doğrudan yapay zekâ operatörlüğü görevlerine (veri etiketleme, prompt, ajan, etik) odaklanır. (2) İlerlemeyi JSON’da saklar ve okunabilir bir metin raporu üretir. (3) Ders kilidi, XP, seviye, seri ve yıldız sistemiyle motivasyonu artırır. (4) Bozuk kayıt dosyasını yedekleyip programı çökertmeden devam eder.

## 2. Kullanılan Teknolojiler

| Teknoloji | Sürüm | Projede kullanımı |
| --- | --- | --- |
| Python | 3.15 | Uygulamanın tamamı; sınıflar, fonksiyonlar, döngüler, koşullar |
| `dataclasses` | Standart | `Kelime`, `Soru`, `Ders`, `Kullanici` sınıfları |
| `json` | Standart | Ders içeriğini ve ilerlemeyi okuma/yazma |
| `pathlib` | Standart | Platformdan bağımsız dosya yolları |
| `datetime` | Standart | Günlük seri ve rapor tarihi |
| `random` | Standart | Soru ve seçenek sırasını karıştırma |
| VS Code | — | Kod yazma ve hata ayıklama |
| Git / GitHub | — | Sürüm kontrolü ve herkese açık depo |
| OpenCode (DeepSeek V4.1 Flash) | — | Yalnızca taslak ve düzenleme desteği; tüm kod açıklanabilir |

Harici kütüphane yoktur; `requirements.txt` yalnızca standart kütüphaneyi belirtir.

## 3. Algoritma Tanımı

1. Program başlar; `sys.stdout` UTF-8’e ayarlanır.
2. `data/dersler.json` okunur; her ders `Kelime`, `Soru` ve `Ders` nesnelerine dönüştürülür.
3. `data/ilerleme.json` varsa okunur; yoksa öğrencinin adı sorulur ve yeni kayıt oluşturulur.
4. Ana menü gösterilir: Dersler, Sözlük, İstatistikler, Rapor, Sıfırla, Çıkış.
5. Menü girişi `secim_al()` ile 0–5 aralığında doğrulanır; hatalı girişte tekrar sorulur.
6. Dersler seçilirse: ders listesi ve kilit durumu gösterilir; önceki ders tamamlanmadan sonraki ders açılmaz.
7. Seçilen dersin soruları `random.shuffle()` ile karıştırılır; her soru sırayla sorulur.
8. Cevap, `Soru.kontrol()` ile küçük/büyük harf ve fazla boşluk farkı gözetilmeden karşılaştırılır.
9. Doğru cevap +10 XP kazandırır; yanlışta doğru cevap ve açıklama gösterilir.
10. Ders bitince doğruluk oranı hesaplanır: %100 → 3 yıldız, %70+ → 2 yıldız, altı → 1 yıldız.
11. Tamamlama bonusu (+25 XP, mükemmelde +10 XP) eklenir; ders sonucu ve öğrenilen terimler kaydedilir.
12. Günlük seri, son çalışma tarihine göre güncellenir; ilerleme JSON’a yazılır.
13. Sözlük, İngilizce/Türkçe arama yapar ve öğrenilen terimleri ✓ ile işaretler.
14. Rapor seçeneği, ilerleme özetini `data/ilerleme_raporu.txt` dosyasına yazar.
15. Çıkışta ilerleme kaydedilir ve döngü sonlanır.

## 4. Sözde Kod

```text
BAŞLA
  dersler ← JSON_DOSYASINDAN_OKU("data/dersler.json")
  kullanici ← ILERLEMEYI_OKU() veya YENI_KULLANICI()
  DÖNGÜ (doğru)
      MENU_GOSTER(kullanici, dersler)
      seçim ← 0..5 ARASINDA_SAYI_AL()
      EĞER seçim = 0 İSE ÇIK
      EĞER seçim = 1 İSE
          ders ← DERS_SEC(dersler, kullanici)   // kilit kontrolü
          EĞER ders ≠ BOŞ İSE
              DERS_CALISTIR(ders, kullanici)
              ILERLEMEYI_KAYDET(kullanici)
      EĞER seçim = 2 İSE SOZLUK_GOSTER(dersler, kullanici)
      EĞER seçim = 3 İSE ISTATISTIK_GOSTER(kullanici, dersler)
      EĞER seçim = 4 İSE RAPOR_YAZ(kullanici, dersler)
      EĞER seçim = 5 İSE SIFIRLA(kullanici)
  DÖNGÜ SONU
BİTİR

FONKSİYON DERS_CALISTIR(ders, kullanici):
  sorular ← KARISTIR(ders.sorular)
  doğru ← 0
  HER soru İÇİN sorular:
      cevap ← SORU_SOR(soru)
      EĞER soru.kontrol(cevap) İSE
          doğru ← doğru + 1
          kullanici.XP_EKLE(10)
      DEĞİLSE YANLIŞ_GERI_BILDIRIM(soru)
  bonus ← 25 + (doğru = soru_sayısı ise 10 değilse 0)
  kullanici.XP_EKLE(bonus)
  kullanici.DERS_TAMAMLA(ders, doğru, soru_sayısı)
  SONUC_GOSTER(...)
FONKSİYON SONU
```

## 5. Akış Diyagramı

Ana akış aşağıdadır. Diyagramın Mermaid kaynağı `docs/akis_diyagrami.md`, PNG çıktısı `docs/ekranlar/akis_diyagrami.png` dosyasındadır.

```mermaid
flowchart TD
    A([Başla]) --> B[Dersleri JSON'dan yükle]
    B --> C{İlerleme dosyası var mı?}
    C -- Hayır --> D[Ad sor / yeni kullanıcı]
    C -- Evet --> E[İlerlemeyi yükle]
    D --> F[Ana menü]
    E --> F
    F --> G{Giriş 0-5}
    G -- 0 --> H([Bitir])
    G -- 1 --> I[Ders seç / kilidi kontrol et]
    I --> J[Soruları karıştır]
    J --> K[Soru sor]
    K --> L{Cevap doğru mu?}
    L -- Evet --> M[+10 XP / doğru geri bildirim]
    L -- Hayır --> N[Doğru cevabı göster]
    M --> O{Soru kaldı mı?}
    N --> O
    O -- Evet --> K
    O -- Hayır --> P[Yıldız, bonus ve seriyi hesapla]
    P --> Q[İlerlemeyi kaydet]
    Q --> F
    G -- 2 --> R[Sözlük araması]
    G -- 3 --> S[İstatistikler]
    G -- 4 --> T[Metin raporu yaz]
    G -- 5 --> U[Onayla ve sıfırla]
    R --> F
    S --> F
    T --> F
    U --> F
```

## 6. UML Sınıf Diyagramı

Diyagramın Mermaid kaynağı `docs/uml.md`, PNG çıktısı `docs/ekranlar/uml.png` dosyasındadır.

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
    Ders "1" o-- "many" Kelime : içerir
    Ders "1" o-- "many" Soru : içerir
    Kullanici "1" --> "many" Ders : tamamlar
    Kullanici ..> Soru : cevaplar
```

## 7. Görev Dağılımı

| Üye | Sorumlu olduğu bölüm / modül | Kullandığı teknoloji ve yapılar |
| --- | --- | --- |
| Hikmet AKMAN (tek kişi) | `main.py`: başlangıç, menü döngüsü, profil ve sıfırlama | Python, `while`, `if/elif`, fonksiyonlar, modül import |
| Hikmet AKMAN | `src/modeller.py`: veri modelleri ve iş kuralları | `dataclass`, sınıf, metot, `set`, `dict`, `datetime` |
| Hikmet AKMAN | `src/icerik.py`: JSON okuma ve sözlük araması | `json`, `pathlib`, liste üreteci, `try/except` |
| Hikmet AKMAN | `src/kayit.py`: kayıt, rapor ve sıfırlama | Dosya okuma/yazma, `json`, `pathlib`, `try/except` |
| Hikmet AKMAN | `src/arayuz.py`: menü, soru ekranları, doğrulama | Fonksiyonlar, `input`, döngü, ANSI renkleri |
| Hikmet AKMAN | `src/motor.py`: ders oturumu ve puanlama | `random.shuffle`, döngü, koşul, modül kullanımı |
| Hikmet AKMAN | `data/dersler.json`, dokümantasyon, diyagramlar | JSON, Markdown, Mermaid, PDF/PPTX |

## 8. Sonuç

Uygulama, 6 ders ve 30 soruyla yapay zekâ operatörlüğüne özel teknik İngilizce pratiği sunar. Öğrenci; ana menüden ders seçebilir, cevaplarına anında geri bildirim alabilir, XP ve yıldız kazanabilir, sözlükte arama yapabilir ve ilerlemesini dosyada saklayabilir. Kaynak kod **473 satırdır** ve 500 satırlık öz sınırın altındadır.

**Karşılaşılan zorluklar:** (1) Türkçe karakterlerin Windows konsolunda bozulmaması için UTF-8 ayarı ve `chcp 65001` gerekti. (2) Cevap karşılaştırmasında büyük/küçük harf ve fazla boşluk sorununu normalize ederek çözdüm. (3) Bozuk JSON dosyasının programı çökertmemesi için yedekleme ve `try/except` ekledim. (4) 500 satır sınırında kalırken okunabilirliği korumak için modülleri ve fonksiyonları dikkatli ayırdım.

**Geliştirme önerileri:** Grafik arayüz (Tkinter), telaffuz için metin-konuşma, yanlış cevapların tekrar sorulması, CSV dışa aktarma, öğretmen paneli ve daha fazla ünite.

**Ekran görüntüleri:** `docs/ekranlar/` klasöründedir.
