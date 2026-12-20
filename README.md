# TechLingo

**Yapay Zekâ Operatörlüğü için Teknik İngilizce Öğrenme Uygulaması**

TechLingo, yapay zekâ operatörlüğü programında okuyan öğrencilerin mesleklerinde karşılaştıkları İngilizce terimleri (veri, model, prompt, ajan, etiketleme, gizlilik vb.) günlük kısa derslerle öğrenmesini sağlayan **Tkinter tabanlı masaüstü uygulamasıdır**. Genel amaçlı İngilizce uygulamalarının aksine tamamen öğrencinin meslek alanına odaklanır.

## Problem

Yapay zekâ operatörü adayları; veri etiketleme kılavuzlarını, model kartlarını, prompt örneklerini ve güvenlik politikalarını çoğunlukla İngilizce okumak zorundadır. Genel İngilizce uygulamaları bu teknik terimleri öğretmediği için öğrenciler alanlarındaki belgeleri anlamakta zorlanır. TechLingo bu boşluğu, alan odaklı 6 kısa ders ve 36 terimle doldurur.

## Özellikler

- **6 ders / 30 soru / 36 terim:** Yapay Zeka Temelleri, Veri ve Model, Prompt ve LLM, Ajanlar ve Otomasyon, Veri Etiketleme, Güvenlik ve Etik.
- **3 soru tipi:** Çoktan seçmeli (EN→TR ve TR→EN), boşluk doldurma ve yazma.
- **Oyunlaştırma:** XP, seviye, günlük seri ve 3 yıldızlı ders değerlendirmesi.
- **Ders kilidi:** Önceki ders tamamlanmadan sonraki ders kartı kilitli kalır.
- **Beyaz temalı masaüstü arayüzü:** Tkinter ile tek pencerede üst gezinme çubuğu (Dersler, Sözlük, İstatistikler), profil özeti ve Çıkış.
- **Sözlük:** İngilizce veya Türkçe yazarken anlık arama; öğrenilen terimler ✓ ile işaretlenir.
- **İstatistikler:** Doğruluk, XP, seviye, ders ve terim ilerlemesi; Rapor Oluştur ve İlerlemeyi Sıfırla düğmeleri.
- **Kalıcı kayıt:** İlerleme `data/ilerleme.json` dosyasında saklanır; çıkışta otomatik kaydedilir.
- **Rapor:** `data/ilerleme_raporu.txt` dosyasına okunabilir özet yazılır; sıfırlama onay ister.
- **Hata toleransı:** Boş cevaplar yok sayılır, bozuk JSON dosyası yedeklenip program çökertilmez.

## Ekran Görüntüleri

| Dersler | Ders sorusu |
| --- | --- |
| ![Dersler](docs/ekranlar/ana_menu.png) | ![Soru](docs/ekranlar/soru.png) |

| Sonuç | Sözlük |
| --- | --- |
| ![Sonuç](docs/ekranlar/sonuc.png) | ![Sözlük](docs/ekranlar/sozluk.png) |

| İstatistikler | İlk açılış |
| --- | --- |
| ![İstatistikler](docs/ekranlar/istatistik.png) | ![Karşılama](docs/ekranlar/giris.png) |

## Kurulum ve Çalıştırma

**Gereksinim:** Python 3.10 veya üzeri (geliştirme: Python 3.15). Harici kütüphane gerekmez; `tkinter` Python ile birlikte gelir.

```bash
cd techlingo
python main.py
```

İlk çalıştırmada adınızı yazıp **Başla** düğmesine basın (veya Enter). Üst çubuktan **Dersler**, **Sözlük** ve **İstatistikler** ekranları arasında geçebilirsiniz. Rapor ve sıfırlama düğmeleri İstatistikler ekranındadır; çıkmak için **Çıkış** düğmesini kullanın.

> Windows'ta `python` yerine `py` kullanabilirsiniz. Rapor ve sıfırlama onayı için Windows'un kendi bilgi pencereleri açılır.

## Proje Yapısı

```text
techlingo/
├── main.py              # Başlangıç noktası: veriyi yükler, arayüzü başlatır
├── src/
│   ├── modeller.py      # Kelime, Soru, Ders, Kullanici sınıfları
│   ├── icerik.py        # JSON ders içeriğini okuma ve sözlük araması
│   ├── kayit.py         # İlerleme kaydı, rapor ve sıfırlama
│   ├── arayuz.py        # Tkinter ekranları, üst çubuk ve düğmeler
│   └── motor.py         # Oturum sınıfı: soru sırası ve puanlama
├── data/
│   └── dersler.json     # 6 ders, 30 soru, 36 terim (veri dosyası)
├── docs/
│   ├── RAPOR.md         # 5 sayfalık rapor metni
│   ├── SUNUM.md         # 11 slaytlık sunum metni
│   ├── akis_diyagrami.md
│   ├── uml.md
│   ├── ekranlar/        # Ekran görüntüleri ve diyagramlar
│   ├── TechLingo_Rapor.pdf
│   ├── TechLingo_Sunum.pptx
│   └── TechLingo_Sunum.pdf
├── requirements.txt
├── .gitignore
└── README.md
```

## Modüller ve Sorumluluklar

| Modül | Sorumluluk | Kullanılan yapılar |
| --- | --- | --- |
| `main.py` | Veriyi yükleyip arayüzü başlatma | fonksiyon, modül import, `if __name__` |
| `src/modeller.py` | Veri modelleri ve iş kuralları | `dataclass`, sınıf, metot, `set`, `dict`, `datetime` |
| `src/icerik.py` | Dersleri JSON'dan okuma, sözlük araması | `json`, `pathlib`, liste üreteci, `try/except` |
| `src/kayit.py` | İlerleme kaydı, rapor dosyası, sıfırlama | dosya okuma/yazma, `json`, `pathlib`, `try/except` |
| `src/arayuz.py` | Tkinter ekranları, gezinme çubuğu, düğmeler, geri bildirim | sınıf, kalıtım, iç içe fonksiyon, olay bağlama, `messagebox` |
| `src/motor.py` | Ders oturumu, karıştırma, cevap kontrolü, XP hesabı | `Oturum` sınıfı, `random.sample`, `random.shuffle`, döngü, koşul |

## Kod Satırı

Yönergeye göre veri dosyaları (`.json`, `.txt`) ve README satır sınırına dahil değildir. Uygulamanın **Python kaynak kodu 952 satırdır** (7 dosya; yorumlar ve boş satırlar dahil) ve yönergenin **1000 satır** sınırının altındadır. Kod PEP 8 biçimine uygundur; `pycodestyle main.py src` sıfır uyarı verir.

## Ekip ve Görev Dağılımı

Tek kişilik proje:

| Üye | Sorumlu olduğu bölüm | Kullandığı teknoloji ve yapılar |
| --- | --- | --- |
| Hikmet AKMAN (tek kişi) | Tüm modüller: `main.py`, `src/*.py`, `data/dersler.json`, dokümantasyon | Python 3.15, `tkinter`, `dataclass`, `json`, `pathlib`, `datetime`, `random`, Git/GitHub |

## Yapay Zekâ Araçlarının Kullanımı

Yönerge gereği açıklama: Projenin taslağı, konsol sürümünün grafik arayüze dönüştürülmesi ve kodun düzenlenmesinde **OpenCode (DeepSeek V4.1 Flash)** yardımcı araç olarak kullanılmıştır. Kullanılan her satır açıklanabilir durumdadır; kod; veri modelleri, JSON okuma, dosya kaydı, arayüz ve ders motoru olarak ayrı ayrı incelenmiştir. Nihai kod ve rapor öğrenci tarafından gözden geçirilmelidir.

## GitHub

Depo: `https://github.com/Hkmtakmn/techlingo` — klonlamak için `git clone https://github.com/Hkmtakmn/techlingo.git`

## Lisans

Eğitim amaçlı proje. MIT Lisansı.
