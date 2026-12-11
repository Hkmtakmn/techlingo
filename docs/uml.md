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
    Ders "1" o-- "many" Kelime : içerir
    Ders "1" o-- "many" Soru : içerir
    Kullanici "1" --> "many" Ders : tamamlar
    Kullanici ..> Soru : cevaplar
```

> PDF için `docs/ekranlar/uml.png` kullanılır.
