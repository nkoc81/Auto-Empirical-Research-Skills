# v2 — Kaynak ve Boşluk Raporu

**Tarih:** 30 Kasım 2026.
**Ayrıntılı kaynak durumu:** `v2_source_status.csv` (sütunlar: yayın türü, hakem değerlendirmesi, dayanak düzeyi, v2'deki statü, bölüm ve işlev).

**Genel uyarılar:**
- **Hiçbir dergi makalesinin tam metni okunmadı.**
- Yayın türü sınıflandırması dergi ve künye bilgisine dayanan bir yargıdır. Her makalenin hakem sürecinden geçip geçmediği tek tek doğrulanmadı ("presumed").

## 1. Sağlam biçimde doğrulananlar

- **Birincil metin okundu:**
  - Mill, *On Liberty*: Econlib'deki 4. baskı (1869); Bölüm I, IV ve V.
  - Pigou, *The Economics of Welfare*: Econlib'deki 4. baskı (1932); Kısım I Bölüm VIII; Kısım II Bölüm IX ve Bölüm XI §13.
  - 1920 ilk baskıyla karşılaştırma yapılmadı.
- **Künye ve özet doğrulandı:** v2'de kullanılması planlanan 85 dergi makalesinin 71'i. Künye Crossref DOI kaydından, özet yayıncı veya OpenAlex kaydından alındı.
- **En yakın 17 çalışmanın künyesi** 30 Kasım'da Crossref DOI uç noktasından yeniden çekildi (`data/v2_crossref_recheck.json`). Yazar, başlık, dergi, cilt, sayı, sayfa ve DOI bilgilerinin hepsi Aşama 1 kaydıyla tutarlı.

| Çalışma | Not |
|---|---|
| Hwang ve Nagac 2015 | — |
| Wendner ve Goulder 2008 | — |
| Da Silva, Bonini ve Matsushita 2026 | Yalnız çevrim içi tarih (21.03.2026); makale numarası 205 |
| Kim 2023 | Sayı 11/2023; çevrim içi 20.12.2022 |
| Lungu 2023 | Sayı 2023; çevrim içi 15.07.2022 |
| Antinyan, Horváth ve Jia 2020 | — |
| Frank 2008 | — |
| Eckerstorfer ve Wendner 2013 | — |
| Gauthier ve Henriet 2023 | *Annals of Economics and Statistics* No. 151; cilt numarası yok |
| Aronsson ve Johansson-Stenman 2018 | — |
| Heffetz 2011 | — |
| Bursztyn, Handel, Jiménez-Durán ve Roth 2025 | — |
| Ireland 1994 | — |
| Perez-Truglia 2020 | — |
| Diamond 1973 | Crossref'te yalnız ilk sayfa (526) var |
| Jacobsen vd. 2020 | — |
| Kopczuk 2003 | — |

## 2. Yalnızca özet veya künye düzeyinde olanlar

- **İkincil özet (8):**
  - Wendner ve Goulder 2008 (MPRA sürümü)
  - Frank 2008
  - Eckerstorfer ve Wendner 2013 (MPRA sürümü)
  - Allcott, Mullainathan ve Taubinsky 2014 (NBER sürümü)
  - O'Donoghue ve Rabin 2006 (kısmi)
  - Ireland 1994 (depo özeti)
  - Kashdan ve Klein 2006
  - Banuri ve Nguyen 2023 (Dünya Bankası çalışma tebliği ve UEA depo özeti)
- **Yalnız künye (6):**
  - Frank 1985
  - Bagwell ve Bernheim 1996
  - Buchanan ve Stubblebine 1962
  - Johansson-Stenman ve Martinsson 2006
  - Kaiser vd. 2022
  - da Costa ve Santos 2023

  Bunlar makalede yalnızca **genel olarak bilinen ana tezleriyle** ve dayanak sınırı belirtilerek kullanılabilir. Tam metin kontrolü önerilir.
- **Sayı yılı ile çevrim içi yılı farklı olanlar** (APA'da sayı yılı esas alınır): Kim 2023 (2022), Lungu 2023 (2022), Bursztyn vd. 2018 (2017), Aronsson, Sjögren ve Yadav 2025 (2024), Agarwal vd. 2020 (2019), De Giorgi vd. 2020 (2019), Siepmann vd. 2022 (2021), Huszár vd. 2022 (2021), Gerrans vd. 2022 (2021), Tyssedal 2026 (2025), Wallace vd. 2020 (2018) ve diğerleri (CSV'de `online_year` sütunu).
  - 2020–2026 sayımı **sayı yılına** göre yapılmıştır.
  - Çevrim içi yıl esas alınırsa sınırdaki iki makale (Agarwal vd. 2020; De Giorgi vd. 2020) 2019'a düşer.

## 3. Çalışma tebliği, kitap ve standart dışı dergi yazıları

**Çalışma tebliği** (70 makale sayısına dahil değil):

| Çalışma | Durum |
|---|---|
| **Bastani, Blumkin ve Micheletto (2024)**, "Rethinking Commodity Taxation: The New Status Redistribution Channel", BGU Monaster Center DP 24-12 | Yayın durumu 30 Kasım 2026'da web aramasıyla yeniden kontrol edildi; **dergi sürümü bulunamadı.** Aynı yazarların *International Economic Review* (2025) makalesi farklı bir konudadır (eğitim sinyali). |
| Bastani vd. (2023), "Taxes and the Division of Social Status", Dondena WP 156 | Yedek |
| Ferrer, Gonzalez ve Nesterova (2025), IZA DP 17604 | — |

**Kitaplar:**

| Durum | Eserler |
|---|---|
| Okundu | Mill; Pigou |
| Okunmadı | Veblen (Gutenberg 30 Kasım'da iki kez HTTP 503; alternatif kopyalar ağ politikası dışında); Goffman 1959 ve 1963; Duesenberry; Tinbergen; Hirsch (kavram Tyssedal 2026 üzerinden); Musgrave; Frank 2011; Bourdieu |

**v2 listesinde olan ama standart araştırma makalesi olmayan dergi yazıları:**

| Tür | Yazılar |
|---|---|
| AER Papers & Proceedings | Frank 2005; Thaler ve Sunstein 2003 |
| Kısa not | Kopczuk 2003; Aronsson ve Johansson-Stenman 2021 |
| Davetli derleme | Slemrod 1990 (JEP) |
| JEL derlemesi | Fleurbaey ve Maniquet 2018 |
| Kanıt derlemesi | Banerjee, Savani ve Shreedhar 2021 |
| Deneme | Marwick 2015 |
| Kavramsal makale | Gorwa 2019 |
| Meta-analiz | Fernandes vd. 2014; Kaiser vd. 2022 |
| Yorum | Kashdan ve Klein 2006 |

**Yedeğe alınan standart dışı yazılar:**
- Hakem değerlendirmesiz hukuk dergisi makalesi: Camerer vd. 2003.
- İki sayfalık yorum: Verduyn, Gugushvili ve Kross 2021.
- Derlemeler: Verduyn vd. 2020; Appel vd. 2016; Bursztyn ve Jensen 2017; Clark vd. 2008; Truyts 2010; Lusardi ve Mitchell 2014; Allcott, Lockwood ve Taubinsky 2019 (JEP).

## 4. Künye veya yayın statüsü belirsiz olanlar

| Kayıt | Belirsizlik |
|---|---|
| Gauthier ve Henriet 2023 | Crossref sayfa alanında yalnız "1" var. Dergi numaralı sayı (No. 151) kullanıyor. Sayfa aralığı doğrulanmadı. |
| Diamond 1973 | Son sayfa Crossref'te yok; sayfa aralığı JSTOR veya yayıncı kaydından doğrulanmalı. |
| Dziemianowicz vb. | v2 listesinde yok (önceki projeye aitti). |
| *FinanzArchiv* 2024 | DOI çözümlenmedi; dışlandı. |
| Kitapların ilk baskı bilgileri | Katalog (WorldCat, Open Library) erişilemedi. |
| Pigou §13 | 1920 baskısındaki yeri doğrulanmadı. |

## 5. Özgünlük iddiası için ek tarama gereken konular — arama kapsamı

**Kullanılan kaynaklar:** OpenAlex (`title_and_abstract.search`, ilgililik sıralı; ilk 25 sonuç), Crossref (DOI doğrulama), web araması. Tüm aramalar 30 Kasım 2026'da yapıldı. Ham kayıtlar: `data/search_hits.tsv` (Aşama 1) ve `data/search_hits_v2.tsv` (v2).
**Kullanılamayanlar:** Scopus, Web of Science, Google Scholar, EconLit, JSTOR, SSRN araması.
**Sınır:** OpenAlex sorguları ilk 25 sonuçla sınırlıydı. Çoğu dizgi konu dışı sonuç döndürdü. Bu nedenle "bulunamadı", yalnızca "bu sorgularla ilk sonuçlarda belirlenemedi" anlamına gelir.

### 5.1 Sergileme eylemini satın almadan ayırma

| Sorgu (OpenAlex) | Tarih | İlk sonuçlardaki ilgili bulgu |
|---|---|---|
| conspicuous display tax | Aşama 1 | Kim 2023 dışında ilgili sonuç yok |
| visibility tax base consumption externality | v2 | İlgili sonuç yok |
| ownership versus display status | v2 | Konu dışı sonuçlar |
| visible consumption taxation signaling | Aşama 1 | Konu dışı sonuçlar |
| *(bilinen eserler, başlık ile)* | — | Frank 1985; Heffetz 2011; Ireland 1994; Bastani vd. 2024 (web) |

**Sonuç:** Görünürlük–vergi ilişkisi literatürde var. "Satın alma ile sergilemenin ayrışması ve hedefleme" birleşimi bu sorgularla belirlenemedi.

**Önerilen ek tarama:**
- EconLit veya Google Scholar'da şu sorgular: "observability" AND "commodity tax" AND (status OR positional); "conspicuous consumption" AND "tax" AND (visibility OR observable).
- Bastani vd. (2024) çalışmasının kaynakçası ve bu çalışmaya atıf yapan çalışmalar (ileri atıf taraması).

### 5.2 Kiralama, ödünç alma ve sahte sahiplik izlenimi

| Sorgu | Tarih | Bulgu |
|---|---|---|
| renting luxury status | v2 | Pantano ve Stylos 2020 (*Psychology & Marketing*) |
| luxury fashion rental consumers | v2 | Jain ve Mishra 2020; Mishra, Jain ve Jham 2021 (yedek) |
| borrowed luxury goods status signal | v2 | İlgili sonuç yok |
| faking wealth social media | v2 | Yalnızca sahte haber ve sahte hesap konuları |
| counterfeit luxury social media display | v2 | Feng vd. 2023 (*JBR*; özet yok, yedek); Wallace vd. 2020 (*J Business Ethics*: "virtual conspicuous consumption") |
| luxury rental access-based consumption status | Aşama 1 | Bardhi ve Eckhardt 2012 (bilinen eser) |

**Sonuç:** Tüketici araştırmasında kiralama ve sahte lüks motivasyonları incelenmiş. Bunların **vergi tabanı** açısından ele alındığı bir çalışma bu sorgularla belirlenemedi.

**Ek tarama önerisi:** "rental" OR "access-based" AND ("luxury tax" OR "VAT" OR "consumption tax"); "counterfeit" AND "status" AND "tax".

### 5.3 Goffman ile kamu maliyesi bağlantısı

| Sorgu | Tarih | Bulgu |
|---|---|---|
| Goffman Veblen conspicuous | Aşama 1 | Tez, ön baskı ve düşük görünürlüklü yayınlar; vergi bağlantısı yok |
| Goffman taxation | Aşama 1 | Koloni dönemi vergi damgası (tarih) dışında ilgisiz |
| Goffman economics status signaling | v2 | Sonuç yok (2 kayıt, ilgisiz) |
| Goffman impression management conspicuous consumption | v2 | Bir M/C Journal makalesi (2007; ilgisiz) |
| dramaturgical consumption social media | Aşama 1 | Sosyoloji ve iletişim çalışmaları; vergi yok |

**Sonuç:** Bu sorgularla Goffman'ı kamu maliyesi veya vergileme kuramına bağlayan bir dergi makalesi belirlenemedi.

**Sınır:** OpenAlex başlık ve özet aramasıdır. Goffman'ın yalnızca metin içinde anıldığı ekonomi makaleleri bu yöntemle bulunamaz. Ek tarama için Google Scholar'da Goffman'a atıf yapan ekonomi ve kamu maliyesi makaleleri aranmalı ("cited by" + "tax" veya "public finance" filtresi).

### 5.4 Diğer açık noktalar

- **Veblen'in birincil metni:** "Wealth must be put in evidence" fikri makale için merkezi; okunmadan alıntılanmayacak.
- **Pigou §13:** 1920 baskısı ile karşılaştırma yapılmadı.
- **Hedef dergilerin yönergeleri:** Kelime sınırı ve kaynakçanın sınıra dahil olup olmadığı okunamadı.
