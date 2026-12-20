# TechLingo — Akış Diyagramı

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

> GitHub, Mermaid kodunu otomatik olarak çizer. PDF için `docs/ekranlar/akis_diyagrami.png` kullanılır.
