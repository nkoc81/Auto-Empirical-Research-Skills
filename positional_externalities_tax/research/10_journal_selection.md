# 10 — Hedef Dergi Seçimi (ön değerlendirme)

**Doğrulama durumu (30 Kasım 2026):**

| Bilgi | Kaynak ve durum |
|---|---|
| ISSN, yayıncı, açık erişim/DOAJ durumu, isteğe bağlı açık erişim ücreti (APC) | OpenAlex kaynak kaydından alındı (`data/journals_openalex.json`) |
| Scopus kapsamı ve SJR çeyrekliği | **Scopus ve SCImago'ya doğrudan erişim yok.** Yalnızca web aramasında doğrulanabilenler yazıldı; diğerleri "doğrulanmadı" olarak işaretlendi |
| Amaç ve kapsam, kuramsal makale politikası, kelime sınırı | Dergi sitelerine erişilmedi. Gönderimden önce her derginin "Instructions for Authors" sayfası kontrol edilmelidir |
| Kabul oranı veya olasılığı | **Tahmin yapılmamıştır** (doğrulanabilir veri yok) |

## 1. Aday dergiler

| Dergi | Yayıncı | Yayın modeli (OpenAlex) | APC (isteğe bağlı açık erişim, USD) | Scopus çeyrekliği | Bu projedeki emsal (doğrulanmış) | Uygunluk notu |
|---|---|---|---|---|---|---|
| **Journal of Economic Issues** | Taylor & Francis (AFEE) | Abonelik; ücretsiz geleneksel yayın var | OpenAlex'te kayıt yok | İkincil kaynaklarda (researcher.life) "Q3 Economics and Econometrics"; yıl belirtilmemiş, **SCImago'dan doğrulanmadı** | Trigg 2001 (Veblen–Bourdieu) | Kurumsal iktisat ve Veblen geleneği; matematiksel olmayan kavramsal makaleler bu gelenekte yaygın. Konuya en uygun dergi. |
| **Economics and Philosophy** | Cambridge UP | Abonelik/hibrit | 3.550 | Doğrulanmadı | **Kim 2023** (lüks vergisi meşruiyeti) | Normatif çerçeve (K1–K3) için güçlü uyum. Kim (2023) ile farkın açıkça gösterilmesi gerekir. |
| **Review of Social Economy** | Routledge | Abonelik | OpenAlex'te kayıt yok | Doğrulanmadı | Bu taramada yok | Sosyal iktisat ve normatif sorular; kavramsal makaleler. |
| **Socio-Economic Review** | Oxford UP | Abonelik/hibrit | 3.718 | Doğrulanmadı | **Lungu 2023** | Ekonomik sosyoloji; ancak dergi çoğunlukla ampirik çalışma yayımlıyor (doğrulanmadı) — risk. |
| **Public Finance Review** | SAGE | Abonelik/hibrit | 3.650 | **2024 SJR 0,410, Q2** (SCImago tablosunun web arama özeti) | Bu taramada yok | Kamu maliyesi hedef kitlesi doğru; ancak dergi model ve ampirik ağırlıklı (doğrulanmadı). Matematiksel model eklendikten sonra daha uygun olabilir. |
| **Behavioural Public Policy** | Cambridge UP | Abonelik/hibrit | 3.550 | Doğrulanmadı | Hausman 2022 (davranışsal refah, kavramsal) | Davranışsal politika ve araç karşılaştırması için uygun; kavramsal yazılar yayımlıyor. |
| **Journal of Economic Behavior & Organization** | Elsevier | Abonelik/hibrit | 3.180 | Doğrulanmadı | Antinyan vd. 2020; Solnick ve Hemenway 1998; Jinkins 2016 | Konu uyumu yüksek; ancak dergi ağırlıklı olarak modelli ve ampirik. Model eklenmeden riskli. |
| **Journal of Economic Psychology** | Elsevier | Abonelik/hibrit | 3.710 | Doğrulanmadı | Bu taramada yok | Ağırlıklı ampirik; uygunluk düşük. |
| **Journal of Behavioral and Experimental Economics** | Elsevier | Abonelik/hibrit | 2.830 | Doğrulanmadı | Bu taramada yok | Deneysel ve ampirik odaklı; uygunluk düşük. |
| **International Journal of Social Economics** | Emerald | Abonelik | OpenAlex'te kayıt yok | Doğrulanmadı | Bu taramada yok | Kavramsal ve disiplinlerarası makalelere açık. Daha düşük riskli bir seçenek. |
| *Ek aday:* **Journal of Institutional Economics** | Cambridge UP | Abonelik/hibrit | 3.550 | Doğrulanmadı | — | Kurumsal alternatifler (Coase, platform yönetişimi) için uygun. |
| *Ek aday:* **Journal of Consumer Policy** | Springer | Abonelik/hibrit | 3.390 | Doğrulanmadı | — | Tüketici politikası araçları (Tablo 2) için uygun; kamu maliyesi vurgusu zayıflar. |

Tüm adaylar abonelik tabanlı veya hibrittir (OpenAlex: `is_oa = false`, DOAJ dışı). Yani **ücretsiz geleneksel yayın seçeneği vardır**; APC yalnızca açık erişim tercih edilirse ödenir. APC değerleri OpenAlex'in kaydettiği değerlerdir ve dergi sitesinden teyit edilmelidir.

## 2. Önerilen sıralama (gerekçeli, ön)

1. **Journal of Economic Issues:** Veblen ve kurumsal iktisat geleneği; Goffman–Veblen sentezi ve kurumsal alternatifler (Coase, platform) doğal olarak bu dergiye uyar. Matematiksel olmayan kavramsal makale bu gelenekte olağandır. Çeyreklik SCImago'dan doğrulanmalıdır.
2. **Economics and Philosophy:** K1–K3'ün normatif tartışması ve Kim (2023) ile doğrudan diyalog. Normatif argümanın titizliği konusunda yüksek bir çıta vardır.
3. **Review of Social Economy:** Sosyal iktisat, normatif politika ve statü konuları.
4. **Behavioural Public Policy:** Davranışsal araçlar ile vergiyi karşılaştıran Tablo 2 ve içsellik–dışsallık ayrımı için uygun.
5. **International Journal of Social Economics:** Disiplinlerarası kavramsal çalışmalara açık, daha düşük riskli seçenek.

*Matematiksel model eklendikten sonra:* **Public Finance Review** ve **Journal of Economic Behavior & Organization** listenin üstüne çıkabilir.

## 3. Gönderimden önce yapılması gerekenler

- SCImago'da her derginin 2024 (veya güncel) çeyrekliği ve kategorisi kontrol edilmeli.
- Her derginin kelime sınırı, özet uzunluğu, atıf stili (APA, Chicago veya Harvard) ve kuramsal makale politikası sitesinden okunmalı.
- Seçilen derginin son beş yılında benzer konuda yayımlanmış makaleler taranmalıdır (bu oturumda yapılamadı).
