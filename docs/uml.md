# TechLingo — UML Sınıf Diyagramı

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

> PDF için `docs/ekranlar/uml.png` kullanılır.
