# TechLingo — Akış Diyagramı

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

> GitHub, Mermaid kodunu otomatik olarak çizer. PDF için `docs/ekranlar/akis_diyagrami.png` kullanılır.
