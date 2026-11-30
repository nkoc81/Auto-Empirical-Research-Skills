# 01 — Tarama Protokolü

**Proje:** Digital Visibility, Positional Externalities and the Limits of Corrective Taxation
**Yöntem türü:** Bütünleştirici literatür taraması (integrative literature review) ve kuramsal çerçeve geliştirme.
**Tarama tarihleri:** 30 Kasım 2026 (tüm aramalar). Ham sonuçlar `data/search_hits.tsv` dosyasında (1.008 satır, 49 arama dizgisi).

> Bu tarama **sistematik derleme veya PRISMA uyumlu bir tarama değildir.** Önceden kayıtlı bir protokol yoktur, tüm sonuçlar taranmamıştır, çift bağımsız eleme yapılmamıştır. Aşağıdaki kayıt, hangi kaynakların neden seçildiğini izlenebilir kılmak içindir.

## 1. Kullanılan ve kullanılamayan veri tabanları

| Kaynak | Durum | Kullanım |
|---|---|---|
| **OpenAlex** (api.openalex.org) | Erişildi | Konu aramaları (`title_and_abstract.search`, ilgililik sıralı), başlık+yazar eşleşmesiyle DOI tespiti, özetler, eski AER/JEL makalelerinin cilt-sayfa bilgisi, dergi kaynak bilgileri |
| **Crossref** (api.crossref.org) | Erişildi (arama ucunda hız sınırı, 429) | Her DOI için künye doğrulaması (yazar, yıl, başlık, dergi, cilt, sayı, sayfa) |
| **Semantic Scholar** | Erişildi, kısıtlı | Eksik özetler için yedek; çoğu istek sonuçsuz kaldı |
| **Europe PMC** | Erişildi | Eksik özetler için yedek (psikoloji makaleleri) |
| **RePEc / IDEAS** | Oturum sırasında erişime açıldı | Elsevier makalelerinde özet yayımlamıyor; sonuç vermedi |
| **Econlib** (econlib.org) | Oturum sırasında erişime açıldı | **Birincil metin okundu:** Pigou, *The Economics of Welfare* (4. bs., 1932); Mill, *On Liberty* (4. bs., 1869) |
| **Project Gutenberg** | Erişime açıldı ancak site bakımdaydı (HTTP 503) | Veblen (1899) birincil metni bu oturumda okunamadı |
| **Web araması** | Erişildi | Çalışma tebliklerinin yayın durumu, eksik özetlerin ikincil kopyaları, dergi bilgileri |
| **Scopus** | **Erişim yok** | Kullanılmadı |
| **Web of Science** | **Erişim yok** | Kullanılmadı |
| **Google Scholar** | **Erişim yok** (otomatik erişim yok) | Kullanılmadı |
| **EconLit** | **Erişim yok** | Kullanılmadı |
| **SCImago (SJR)**, **WorldCat**, **Open Library** | **Erişim yok** | Dergi çeyreklikleri ve kitap katalog kayıtları doğrudan doğrulanamadı |

Bu nedenle çalışmada hiçbir kaynak için atıf sayısı, indeks durumu veya "en çok atıf alan" nitelendirmesi kullanılmayacaktır. OpenAlex atıf sayıları yalnızca aramaları sıralamak için kullanıldı.

## 2. Arama dizgileri

Aramalar dört konu grubu (A–D) ile özgünlük denetimi (G) için yapıldı. Çoğu aramada `type:article` filtresi, güncel literatür için ayrıca `from_publication_date:2018/2019/2020-01-01` filtresi kullanıldı.

| Grup | Arama dizgileri (OpenAlex, başlık+özet) |
|---|---|
| **A. Sosyoloji ve dijital tüketim** | social media conspicuous consumption · Instagram status signaling luxury · Goffman self-presentation social media · context collapse audience · influencer sponsorship disclosure · algorithmic amplification · digital status signaling · luxury rental access-based consumption status |
| **B. Davranışsal iktisat ve refah** | social media envy upward social comparison · positional concerns relative consumption · keeping up with the Joneses consumption · relative income household debt borrowing · social media welfare deactivation · conspicuous consumption household · visible consumption inequality · social media spending debt · fear of missing out consumption |
| **C. Kamu maliyesi ve vergileme** | luxury tax · positional goods taxation · status optimal taxation relative consumption · conspicuous consumption tax · progressive consumption tax · second-best Pigouvian tax imperfect targeting · internalities sin taxes · behavioral public finance · visible consumption taxation signaling · optimal taxation social comparison · status signaling optimal tax · relative consumption optimal tax · Veblen goods demand price · externalities internalities corrective · optimal commodity taxation heterogeneous · Pigouvian tax proxy imperfect |
| **D. Meşruiyet ve alternatif politikalar** | behavioral welfare economics normative · envy social welfare · horizontal equity taxation · financial education effects meta-analysis · buy now pay later · nudges versus taxes · harm principle paternalism economics · consumer sovereignty · platform governance regulation |
| **G. Özgünlük denetimi** | Goffman Veblen conspicuous · Goffman taxation · dramaturgical consumption social media · conspicuous display tax · principle of targeting externality tax · externality tax base mismatch · positional goods social media · harm principle taxation consumption |
| **Tohum ve bilinen eserler** | Başlık+ilk yazar eşleşmesi: 117 bilinen makale (`data/candidates_known.tsv`) + 7 tohum çalışma + sonradan eklenen 14 makale |

Konu aramaları ilgililik sıralamasına rağmen gürültülü sonuç verdi (örneğin "luxury tax" sorgusu spor liglerindeki "luxury tax" uygulamasını getirdi). Bu yüzden alan bilgisine dayalı bilinen eserler, başlık ve yazar eşleşmesiyle ayrıca doğrulandı.

## 3. Dahil etme ve dışlama ölçütleri

**Dahil:**
- İngilizce, hakemli dergi makalesi (70 makale şartı için).
- Araştırma sorusundaki bir mekanizmayı, kuramsal tartışmayı, ampirik bulguyu veya karşı görüşü doğrudan desteklemesi: statü, görünürlük, sosyal karşılaştırma, konumsal dışsallık, düzeltici vergileme, vergi tabanı tasarımı, meşruiyet veya alternatif araçlar.
- Künyesinin Crossref'te (veya DOI öncesi makalelerde OpenAlex'te) doğrulanabilmesi.

**Dışlanan:**
- Konu dışı eşleşmeler (spor liglerindeki luxury tax, tıp vb.).
- Künyesi doğrulanamayanlar. Örnek: *FinanzArchiv* 2024 "How should consumption be taxed?" (DOI Crossref'te çözümlenmedi).
- Bulgusuna ilişkin hiçbir özete erişilemeyen ve ana tezi de genel olarak bilinmeyenler.
- Çalışma tebliğleri, kitaplar, raporlar. Bunlar ayrı tablolarda tutuldu ve 70 makale sayısına **dahil edilmedi.**

**Güncellik:** 2020 ve sonrası öncelikli. Temel eski çalışmalar (Diamond 1973, Coase 1960, Frank 1985, Heffetz 2011 vb.) mekanizma veya kavram kaynağı olarak tutuldu.

## 4. Doğrulama yöntemi ve düzeyleri

Her kayıt için doğrulama düzeyi matriste belirtilmiştir.

| Düzey | Anlamı |
|---|---|
| **A** | Crossref künyesi + yayıncı veya OpenAlex özeti okundu |
| **B** | Künye doğrulandı; özet ikincil kaynaktan (web araması: MPRA/RePEc/NBER/depo kopyası) okundu |
| **C** | Künye doğrulandı; özete erişilemedi. Kaynak yalnızca **genel olarak bilinen ana tezi** için kullanılacak; Aşama 2'de tam metin kontrolü gerekir |
| **P** | Birincil metin okundu (Mill 1859/1869; Pigou 1920/1932, Econlib) |

**Hiçbir dergi makalesinin tam metni okunmamıştır.** Makaledeki iddialar özet düzeyiyle sınırlı tutulacaktır.

## 5. Sonuç sayıları (30 Kasım 2026)

| | Sayı |
|---|---|
| Künyesi doğrulanan dergi makalesi | 175 |
| — çekirdek (en yakın / merkezî) | 43 |
| — destekleyici (planlanan kullanım) | 109 |
| — yedek (doğrulandı, henüz kullanım planı yok) | 23 |
| Planlanan kullanımdakiler içinde 2020–2026 | 49 |
| Doğrulama düzeyi A / B / C | 130 / 6 / 39 |
| Çalışma tebliği (makale sayısına dahil değil) | 3 (Bastani vd. 2023, 2024; Ferrer vd. 2025) |
| Klasik kitap | 14 (bkz. `04_theoretical_foundations.md`) |

5.000 kelimelik bir makalede 152 makaleye anlamlı atıf yapılamaz. Aşama 2'de bu havuzdan **yaklaşık 80–90 makale** seçilecek; en az 35'inin 2020 ve sonrasına ait olması korunacaktır. Seçilmeyenler kaynakçadan çıkarılacaktır.
