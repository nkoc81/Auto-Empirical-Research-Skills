# Kaynak Denetimi — Aşama 1

**Tarih:** 30 Kasım 2026. Bu denetim makale yazılmadan önceki kaynak havuzunu kapsar; atıf ve kaynakça eşleşmesi Aşama 2–3'te ayrıca denetlenecektir.

## 1. Yöntem

- **DOI'li makaleler:** Her DOI Crossref `works/{doi}` uç noktasından çekildi. Yazar, yıl, başlık, dergi, cilt, sayı ve sayfa bilgileri bu kayıttan alındı. Ham kayıtlar `data/cache/cr_*.json` dosyalarında.
- **DOI'si olmayan eski makaleler:** Bagwell ve Bernheim 1996, Frank 1985, Baumol 1972, Mishan 1971 ve Kashdan ve Klein 2006. Bunlar OpenAlex kaydından doğrulandı (`data/meta_nodoi.json`).
- **Özetler:** OpenAlex, Semantic Scholar, Europe PMC; yedek olarak web araması.
- **Başlık ve yazar eşleştirmesi:** Normalleştirilmiş başlık benzerliği 0,80'in üzerinde olmalı ve ilk yazarın soyadı yazar listesinde geçmelidir (`scripts/resolve_titles.py`).

## 2. Düzeltilen veya dikkat gerektiren kayıtlar

| Kayıt | Sorun | İşlem |
|---|---|---|
| Bastani, Blumkin ve Micheletto (2024) "Rethinking the Taxation of Luxuries" | Bu başlık bulunamadı | Gerçek başlık: "Rethinking Commodity Taxation: The New Status Redistribution Channel" (BGU DP 24-12). Dergi sürümü yok; makale sayısına dahil edilmedi. |
| "Curbing the Consumption of Positional Goods…" (2020) | Brief'te yazar adı yoktu | Antinyan, Horváth ve Jia, *JEBO* 179 |
| Keen ve Slemrod (2017) | OpenAlex IMF çalışma tebliğine yönlendirdi; ilk deneme yanlış DOI'ye gitti | Dergi sürümü: *JPubE* 152, 133–142, DOI 10.1016/j.jpubeco.2017.04.006 |
| De Giorgi vd. (2020), Kaiser vd. (2022) | OpenAlex SSRN kaydına yönlendirdi | Dergi DOI'leri kullanıldı (*RES* 87(1); *JFE* 145(2)) |
| Coase (1960) | OpenAlex kitap bölümü yeniden basımına yönlendirdi | *JLE* 3, DOI 10.1086/466560 |
| `aronsson2015jebo` anahtarı | Yazarlar aslında Mujcic ve Frijters | Anahtar `mujcic2015` olarak düzeltildi |
| *FinanzArchiv* 2024 "How should consumption be taxed?" | DOI Crossref'te çözümlenmedi | Dışlandı |

## 3. Doğrulama düzeyleri (175 makale)

| Düzey | Sayı | Açıklama |
|---|---|---|
| A | 130 | Künye + yayıncı veya OpenAlex özeti okundu |
| B | 6 | Künye + ikincil kaynaktan özet (web araması: MPRA/RePEc/NBER/depo) |
| C | 39 | Künye doğru; özet erişilemedi. Yalnız bilinen ana tez için kullanılabilir; tam metin kontrolü gerekli |

C düzeyindeki **çekirdek** kaynaklar: Frank 1985, Bagwell ve Bernheim 1996, Buchanan ve Stubblebine 1962, Johansson-Stenman ve Martinsson 2006, Kaiser vd. 2022.

## 4. Kitaplar

Kitapların ilk baskı bilgileri standart katalog bilgisidir. WorldCat ve Open Library erişilemediği için katalog karşılaştırması yapılmadı.

| Eser | Okunan sürüm |
|---|---|
| Mill, *On Liberty* | 4. bs. 1869 (Econlib) |
| Pigou, *The Economics of Welfare* | 4. bs. 1932 (Econlib) |
| Veblen ve diğer klasikler | Okunmadı |

## 5. Uydurma veya hayali kaynak kontrolü

- Tüm makale künyeleri bir kayıt sisteminden (Crossref veya OpenAlex) alınmıştır; elle girilmiş DOI, cilt veya sayfa yoktur.
- Brief'teki tek sorunlu kayıt (Bastani vd. 2024 başlığı) yukarıda raporlandı.
