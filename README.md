# TechLingo

**Yapay Zekâ Operatörlüğü için Teknik İngilizce Öğrenme Uygulaması**

TechLingo, yapay zekâ operatörlüğü programında okuyan öğrencilerin mesleklerinde karşılaştıkları İngilizce terimleri (veri, model, prompt, ajan, etiketleme, gizlilik vb.) günlük kısa derslerle öğrenmesini sağlayan **Python konsol uygulamasıdır**. Genel amaçlı İngilizce uygulamalarının aksine tamamen öğrencinin meslek alanına odaklanır.

## Problem

Yapay zekâ operatörü adayları; veri etiketleme kılavuzlarını, model kartlarını, prompt örneklerini ve güvenlik politikalarını çoğunlukla İngilizce okumak zorundadır. Genel İngilizce uygulamaları bu teknik terimleri öğretmediği için öğrenciler alanlarındaki belgeleri anlamakta zorlanır. TechLingo bu boşluğu, alan odaklı 6 kısa ders ve 36 terimle doldurur.

## Özellikler

- **6 ders / 30 soru / 36 terim:** Yapay zekâ temelleri, veri ve model, prompt ve LLM, ajanlar, veri etiketleme, güvenlik ve etik.
- **5 soru tipi:** Çoktan seçmeli, yazma, boşluk doldurma, Türkçe→İngilizce ve İngilizce→Türkçe.
- **Oyunlaştırma:** XP, seviye, günlük seri ve 3 yıldızlı ders değerlendirmesi.
- **Ders kilidi:** Önceki ders tamamlanmadan sonraki ders açılmaz.
- **Sözlük:** İngilizce veya Türkçe arama; öğrenilen terimler ✓ ile işaretlenir.
- **İstatistikler:** Doğruluk, XP, seviye, ders ve terim ilerlemesi.
- **Kalıcı kayıt:** İlerleme `data/ilerleme.json` dosyasında saklanır.
- **Rapor:** `data/ilerleme_raporu.txt` dosyasına okunabilir özet yazılır.
- **Hata toleransı:** Geçersiz menü girişleri, boş cevaplar ve bozuk JSON dosyası programı çökertmez.
- **Renkli konsol:** Windows Terminal / VS Code terminalinde renkli geri bildirim.

## Ekran Görüntüleri

| Ana menü | Ders ekranı |
| --- | --- |
| ![Ana menü](docs/ekranlar/ana_menu.png) | ![Ders](docs/ekranlar/ders.png) |

| Sonuç | İstatistikler |
| --- | --- |
| ![Sonuç](docs/ekranlar/sonuc.png) | ![İstatistikler](docs/ekranlar/istatistik.png) |

## Kurulum ve Çalıştırma

**Gereksinim:** Python 3.10 veya üzeri (geliştirme: Python 3.15). Harici kütüphane gerekmez.

```bash
cd techlingo
python main.py
```

İlk çalıştırmada adınız sorulur. Menüden `1` ile derslere, `2` ile sözlüğe, `3` ile istatistiklere ulaşabilirsiniz. Çıkmak için `0` yazın.

> Windows'ta Türkçe karakterler bozuk görünürse: `chcp 65001` komutunu çalıştırın veya Windows Terminal kullanın.

## Proje Yapısı

```text
techlingo/
├── main.py              # Başlangıç noktası ve ana menü döngüsü
├── src/
│   ├── modeller.py      # Kelime, Soru, Ders, Kullanici sınıfları
│   ├── icerik.py        # JSON ders içeriğini okuma ve sözlük araması
│   ├── kayit.py         # İlerleme kaydı, rapor ve sıfırlama
│   ├── arayuz.py        # Menüler, sorular, renkler ve ekranlar
│   └── motor.py         # Ders oturumu ve puanlama
├── data/
│   └── dersler.json     # 6 ders, 30 soru, 36 terim (veri dosyası)
├── docs/
│   ├── RAPOR.md         # 5 sayfalık rapor metni
│   ├── SUNUM.md         # 11 slaytlık sunum metni
│   ├── akis_diyagrami.md
│   ├── uml.md
│   ├── ekranlar/        # Ekran görüntüleri
│   ├── TechLingo_Rapor.pdf
│   └── TechLingo_Sunum.pptx
├── requirements.txt
├── .gitignore
└── README.md
```

## Modüller ve Sorumluluklar

| Modül | Sorumluluk | Kullanılan yapılar |
| --- | --- | --- |
| `main.py` | Programı başlatma, menü döngüsü, profil ve sıfırlama akışı | fonksiyon, `while`, `if/elif`, modül import |
| `src/modeller.py` | Veri modelleri ve iş kuralları | `dataclass`, sınıf, metot, `set`, `dict`, `datetime` |
| `src/icerik.py` | Dersleri JSON'dan okuma, sözlük araması | `json`, `pathlib`, liste üreteci, `try/except` |
| `src/kayit.py` | İlerleme kaydı, rapor dosyası, sıfırlama | dosya okuma/yazma, `json`, `pathlib`, `try/except` |
| `src/arayuz.py` | Menüler, soru ekranları, renkler, doğrulama | fonksiyonlar, `input`, döngü, ANSI renkleri |
| `src/motor.py` | Ders oturumu, cevap kontrolü, XP hesabı | `random.shuffle`, döngü, koşul, modül kullanımı |

## Kod Satırı

Yönergeye göre veri dosyaları (`.json`, `.txt`) ve README satır sınırına dahil değildir. Uygulamanın **Python kaynak kodu 473 satırdır** (yorumlar dahil, boş satırlar dahil) ve 500 satırlık öz sınırın altındadır.

## Ekip ve Görev Dağılımı

Tek kişilik proje:

| Üye | Sorumlu olduğu bölüm | Kullandığı teknoloji ve yapılar |
| --- | --- | --- |
| Öğrenci (tek kişi) | Tüm modüller: `main.py`, `src/*.py`, `data/dersler.json`, dokümantasyon | Python 3.15, `dataclass`, `json`, `pathlib`, `datetime`, `random`, Git/GitHub |

> Raporda kendi ad-soyad ve öğrenci numaranızı kullanın.

## Yapay Zekâ Araçlarının Kullanımı

Yönerge gereği açıklama: Projenin taslağı ve kodun düzenlenmesinde **OpenCode (DeepSeek V4.1 Flash)** yardımcı araç olarak kullanılmıştır. Kullanılan her satır açıklanabilir durumdadır; kod; veri modelleri, JSON okuma, dosya kaydı, arayüz ve ders motoru olarak ayrı ayrı incelenmiştir. Nihai kod ve rapor öğrenci tarafından gözden geçirilmelidir.

## GitHub

Depo bağlantısı: `https://github.com/Hkmtakmn/techlingo`

> Yayınlamadan sonra bu satırı gerçek bağlantıyla değiştirin. Ayrıntılı adımlar `docs/GITHUB_KURULUM.md` dosyasındadır.

## Lisans

Eğitim amaçlı proje. MIT Lisansı.
