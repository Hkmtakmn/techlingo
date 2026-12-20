# GitHub'a Yükleme Rehberi (Başlangıç Seviyesi)

Bu rehber, TechLingo projesini herkese açık (public) bir GitHub deposuna yüklemek için gereken adımları en baştan anlatır. Git bu bilgisayarda kurulu (`C:\Program Files\Git\cmd\git.exe`); GitHub Desktop da yüklüdür.

> **Mevcut durum:** Depo oluşturuldu ve yayınlandı: <https://github.com/Hkmtakmn/techlingo>. Aşağıdaki adımlar, projeyi başka bir bilgisayarda yeniden yayınlamak veya depoyu sıfırdan kurmak isteyenler içindir.

> **Önemli:** Depo **public** olmalıdır. Öğretmen `https://github.com/Hkmtakmn/techlingo` adresini görebilmelidir.

---

## 1. GitHub Hesabı ve Depo Oluşturma

1. <https://github.com> adresine gir, hesabın yoksa **Sign up** ile oluştur.
2. Sağ üstteki **+** → **New repository**.
3. Ayarlar:
   - **Repository name:** `techlingo`
   - **Description:** `Yapay zeka operatörlüğü için Tkinter masaüstü uygulaması`
   - **Public** seçili olsun.
   - **Add a README file**, **.gitignore**, **license** kutularını **işaretleme** (dosyalar projede hazır).
4. **Create repository** düğmesine bas. Açılan sayfadaki HTTPS adresini kopyala:
   `https://github.com/Hkmtakmn/techlingo.git`

---

## 2. Yol A: GitHub Desktop (en kolay)

1. **GitHub Desktop** uygulamasını aç → **File → Add local repository**.
2. Klasör olarak şunu seç:
   `C:\Users\m1er2\OneDrive\Belgeler\Varsayılan Proje\techlingo`
3. “Bu klasör bir Git deposu değil” uyarısı çıkarsa **create a repository** bağlantısına bas.
4. Sol üstte **Current repository → techlingo** görünür.
5. Sağ üstte **Publish repository** düğmesine bas:
   - **Name:** `techlingo`
   - **Keep this code private** kutusunu **boş bırak** (public olmalı).
6. **Publish repository** → depo GitHub’da oluşur.

Bundan sonra her değişiklikte:

1. Sol panelde değişen dosyaları görürsün.
2. Alt soldaki **Summary** alanına anlamlı bir mesaj yaz (ör. `Ders motoru ve puanlama eklendi`).
3. **Commit to main** → **Push origin**.

---

## 3. Yol B: Terminal (Git komutları)

PowerShell’i proje klasöründe aç:

```powershell
cd "C:\Users\m1er2\OneDrive\Belgeler\Varsayılan Proje\techlingo"

git init
git branch -M main
git config user.name "Ad Soyad"
git config user.email "eposta@ornek.com"

git add .
git commit -m "TechLingo: Python konsol uygulaması ilk sürüm"
git remote add origin https://github.com/Hkmtakmn/techlingo.git
git push -u origin main
```

İlk `push` sırasında tarayıcı açılır; GitHub hesabınla giriş yapıp izin ver. Alternatif olarak **Personal Access Token** kullanabilirsin (GitHub → Settings → Developer settings → Tokens).

Sonraki değişiklikler:

```powershell
git add .
git commit -m "Kısa ve anlamlı açıklama"
git push
```

---

## 4. Anlamlı Commit Planı (10+ commit)

Tek seferde “hepsini yükle” yerine dosyaları mantıklı gruplara ayır. Aşağıdaki sıra hem okunabilir bir geçmiş oluşturur hem de her commit’in ne yaptığını gösterir.

| # | Commit mesajı | Eklenen dosyalar |
| --- | --- | --- |
| 1 | `Proje iskeleti ve README eklendi` | `README.md`, `.gitignore`, `LICENSE`, `requirements.txt` |
| 2 | `Veri modelleri oluşturuldu` | `src/__init__.py`, `src/modeller.py` |
| 3 | `Ders içeriği ve JSON okuma eklendi` | `data/dersler.json`, `src/icerik.py` |
| 4 | `İlerleme kaydı ve rapor yazma eklendi` | `src/kayit.py` |
| 5 | `Tkinter arayüzü ve doğrulama eklendi` | `src/arayuz.py` |
| 6 | `Ders motoru ve puanlama eklendi` | `src/motor.py` |
| 7 | `Ana program ve pencere başlatma tamamlandı` | `main.py` |
| 8 | `Proje raporu yazıldı` | `docs/RAPOR.md` |
| 9 | `Sunum metni ve diyagram kaynakları eklendi` | `docs/SUNUM.md`, `docs/akis_diyagrami.md`, `docs/uml.md` |
| 10 | `Akış ve UML diyagramları eklendi` | `docs/ekranlar/akis_diyagrami.png`, `docs/ekranlar/uml.png` |
| 11 | `Ekran görüntüleri eklendi` | `docs/ekranlar/*.png` |
| 12 | `PDF rapor ve PPTX sunum eklendi` | `docs/TechLingo_Rapor.pdf`, `docs/TechLingo_Sunum.pptx` |
| 13 | `GitHub kurulum rehberi eklendi` | `docs/GITHUB_KURULUM.md` |
| 14 | `Arayüz Tkinter ile masaüstü uygulamasına dönüştürüldü` | `main.py`, `src/arayuz.py`, `src/motor.py`, `docs/` |

Örnek (ilk üç commit):

```powershell
git add README.md .gitignore LICENSE requirements.txt
git commit -m "Proje iskeleti ve README eklendi"

git add src/__init__.py src/modeller.py
git commit -m "Veri modelleri oluşturuldu"

git add data/dersler.json src/icerik.py
git commit -m "Ders içeriği ve JSON okuma eklendi"
```

### Commit’leri günlere yaymak

Öğretmen “farklı günlerde commit” bekliyorsa, yukarıdaki adımları **6–12 Aralık 2026** arasına dağıt. Örneğin:

| Tarih | Commit |
| --- | --- |
| 6 Aralık | 1–2 |
| 7 Aralık | 3 |
| 8 Aralık | 4 |
| 9 Aralık | 5 |
| 10 Aralık | 6–7 |
| 11 Aralık | 8–10 |
| 12 Aralık | 11–13 + son kontrol |

Her gün küçük bir iyileştirme yapıp commit atmak en doğrusudur (ör. bir yazım düzeltmesi, yeni bir açıklama satırı). Commit tarihlerini elle geriye almak (`--date`) teknik olarak mümkündür ancak gerçek çalışma geçmişini yansıtmadığı için önerilmez.

---

## 5. Yükleme Sonrası Kontrol Listesi

- [ ] Depo **Public** görünüyor.
- [ ] Ana sayfada `README.md` düzgün açılıyor; ekran görüntüleri görünüyor.
- [ ] `main.py`, `src/`, `data/dersler.json` ve `docs/` klasörleri depoda var.
- [ ] `data/ilerleme.json` ve `data/ilerleme_raporu.txt` **yok** (kişisel çalışma kaydı yüklenmemeli).
- [ ] `__pycache__` klasörü **yok**.
- [ ] `docs/TechLingo_Rapor.pdf` ve `docs/TechLingo_Sunum.pptx` açılıyor.
- [ ] README’deki GitHub bağlantısı gerçek kullanıcı adını gösteriyor.
- [ ] Commit sayısı 10’dan fazla ve mesajlar anlamlı.

---

## 6. Sık Karşılaşılan Sorunlar

| Sorun | Çözüm |
| --- | --- |
| `remote origin already exists` | `git remote set-url origin https://github.com/Hkmtakmn/techlingo.git` |
| `Authentication failed` | GitHub Desktop ile giriş yap veya Personal Access Token kullan. |
| Türkçe karakterler bozuk | Terminalde `chcp 65001` çalıştır; dosyalar UTF-8 kaydedilmiş olmalı. |
| Yanlışlıkla `ilerleme.json` yüklendi | `git rm --cached data/ilerleme.json` → commit → push. |
| Büyük dosya uyarısı | `docs/ekranlar/` dışındaki büyük dosyaları depoya ekleme. |
| README’de resim görünmüyor | Dosya yolları büyük/küçük harfe duyarlıdır; `docs/ekranlar/ana_menu.png` yazımını kontrol et. |

---

## 7. Depoyu Güncelleme

Projede sonradan değişiklik yaparsan:

```powershell
cd "C:\Users\m1er2\OneDrive\Belgeler\Varsayılan Proje\techlingo"
git status
git add -A
git commit -m "Rapor ve sunum son düzeltmeler"
git push
```

GitHub Desktop kullanıyorsan aynı işlem **Commit to main → Push origin** ile yapılır.

---

## 8. Teslimden Önce

1. Uygulamayı temiz bir klasörde çalıştır: `python main.py` (Tkinter penceresi açılmalı).
2. `docs/TechLingo_Rapor.pdf` dosyasını yazdır (en fazla 5 sayfa).
3. `docs/TechLingo_Sunum.pptx` dosyasını aç, 11 slaytı ve konuşmacı notlarını kontrol et.
4. GitHub bağlantısını raporun kapak sayfasına ve sunumun son slaytına yaz.
5. Sunum günü canlı demo için `python main.py` komutunu önceden dene; yedek olarak ekran görüntülerini açık tut.
