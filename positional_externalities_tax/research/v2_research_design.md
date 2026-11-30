# v2 — Revize Araştırma Tasarımı

**Tarih:** 30 Kasım 2026. **Durum:** Araştırmacı onayına sunulacak tasarım paketi. Tam makale yazılmamıştır.

**Bağlantılı dosyalar:**

| Dosya | İçerik |
|---|---|
| `v2_claim_audit.md` | İddia denetimi |
| `v2_source_status.csv` | Her kaynağın türü, dayanağı ve v2'deki işlevi |
| `v2_source_gap_report.md` | Kaynak ve boşluk raporu, arama kayıtları |

Aşama 1 dosyaları değiştirilmemiştir.

---

## 1. Kısa değerlendirme

### Önceki tasarımın güçlü yanları
- Mill ve Pigou birincil metinden okunmuştu. Bu sayede "Pigou konumsal etkileri görmedi" türünden bir hata baştan engellendi; Pigou (1932, Kısım II Bölüm XI §13) konumsal mallar için vergiyi zaten tartışıyor.
- Vergi tabanı–dışsallık uyumsuzluğu doğru biçimde hedefleme literatürüne bağlanmıştı (Diamond, Kopczuk, Jacobsen vd., Gauthier ve Henriet).
- Karşı kanıtlar (Coibion vd. 2020; Orben ve Przybylski 2019; Meier vd. 2020) ve karşı argümanlar ayrıntılı derlenmişti.
- Kaynak künyeleri bir kayıt sisteminden alınmıştı; elle girilmiş DOI yoktu.

### Düzeltilmesi gereken temel sorunlar
1. **Ana tez fazla güçlüydü.** "Kaynak satın alma değil sergilemedir" ifadesi literatürle uyumsuz. Konumsal etkiler sergileme olmadan da doğar: gelir karşılaştırması, kıt mallarda sıra, sahiplik bilgisi. Sergileme bir **kanal ve büyütücüdür**, bazı durumlarda sinyali satın almadan bağımsız üretir (iddia A1).
2. **Özgünlük iddiaları fazla genişti.** Satın alma dışı sinyaller (kiralama, sahte, sanal) tüketici araştırmasında biliniyor. Görünürlük–vergi ilişkisi Frank 1985, Ireland 1994 ve Bastani vd. 2024 tarafından kısmen ele alınmış. Bu yüzden "özgün katkı" yerine "kuramsal uzantı" denmeli (A2).
3. **K3/K6 eşik hiyerarşisi** literatürden çıkarılamıyor; kaldırıldı (B1).
4. **K2 adı** yerleşik değil; K4 ve K5 iki farklı nesneyi karıştırıyordu (B3–B5).
5. **Tablo 2** (12×6) sınıra sığmıyor ve kanıtsız hücreler üretiyor (B7).
6. **Kelime planı** kaynakçanın sayılması olasılığını hesaba katmıyordu. Kaynakça dahil 5.000 kelimeyle 70+ makale hedefi çatışıyor (D13).
7. **"175 doğrulanmış makale" sayısı** derleme, P&P yazısı, not, yorum ve bir hukuk dergisi makalesini araştırma makalesiyle karıştırıyordu (D10).
8. **Goffman ve Veblen** birincil metinden okunamadı. Köprü ikincil literatür üzerinden ve daha dar bir işlevle kurulmalı (C1–C2).

### Bugün savunulabilir katkı
Makale yeni bir dışsallık türü veya yeni bir vergi ilkesi önermez. Satın alma tabanlı düzeltici vergilerin hedefleme literatürünü, **statü sinyalinin satın almadan kısmen bağımsız üretilip yayıldığı** (sergileme, kiralama, sanal veya sahte sahiplik izlenimi, platformun büyütmesi) durumlara uygular. Bu uyumsuzluğun hangi koşullarda hedeflemeyi zayıflattığını ve hangi koşullarda satın alma tabanının yine de makul bir yaklaşık araç olduğunu belirler. Bunu, var olan dışsallığın vergiyle düzeltilmesinin uygunluğunu sorgulayan altı değerlendirme sorusuyla birleştirir.

---

## 2. Başlık seçenekleri (en fazla üç)

| # | Başlık (İngilizce) | Türkçe açıklama |
|---|---|---|
| **1 (tercih)** | **When Display Decouples from Purchase: Digital Visibility, Positional Externalities and the Targeting of Corrective Taxes** | Katkının özü (satın alma ile sergilemenin ayrışması ve hedefleme) başlıktadır. Pigou'yu yanlış temsil etmez. Paylaşım vergisi önerdiği izlenimini vermez. |
| 2 | **Taxing the Social Stage? Digital Visibility, Positional Externalities and the Suitability of Purchase-Based Corrective Taxes** | Goffman metaforunu korur. Soru işareti ve "purchase-based" ifadesi, sosyal medya paylaşımlarının vergilendirilmesi önerildiği izlenimini önler. *JEI* gibi kurumsal ve sosyolojik dergilerde çekici olabilir. |
| 3 | **Positional Externalities in the Digital Age: Purchase, Display and the Limits of Corrective Taxation** | Daha nötr ve kamu maliyesi odaklı. Katkı başlıkta daha az belirgin. |

**Tercih gerekçesi:** 1 numaralı başlık hem kamu maliyesi katkısını hem de iddianın kapsamını doğru gösterir. "Beyond Pigou" ve "Limits of Pigouvian…" gibi Pigou'yu dışarıda bırakan ifadeler kullanılmadı. Pigou konumsal malları ele almış ve bu tür vergilerin alanını "even under a perfectly wise and perfectly virtuous Government" diye kendisi sınırlamıştır (1932, Kısım II Bölüm XI §13).

---

## 3. Ana araştırma sorusu ve alt sorular

**Ana soru:**
> **RQ.** Under what conditions does a purchase-based corrective tax remain an adequate instrument for positional externalities when the visibility of consumption—increasingly shaped by digital platforms—varies independently of purchase?

*Türkçe:* Tüketimin görünürlüğü (giderek dijital platformlarca biçimlenen) satın almadan bağımsız değiştiğinde, satın alma tabanlı düzeltici bir vergi konumsal dışsallıklar için hangi koşullarda yeterli bir araç olarak kalır?

**Alt sorular:**
- **SQ1.** Through which channels—possession, display, audience response and platform amplification—does consumption give rise to positional effects, and which of these channels does digital visibility alter?
- **SQ2.** When display and purchase diverge, under what conditions does the purchase base lose, and under what conditions does it retain, its targeting power?
- **SQ3.** Beyond the existence of an external cost, which assessment questions bear on the choice between purchase-based levies, broader tax bases and selected non-tax instruments?

---

## 4. Katkı paragrafı

**İngilizce:**
> This paper does not argue that positional externalities are new, that they warrant taxation, or that tax bases are imperfect proxies; each of these is established, from Pigou's discussion of goods desired for distinction to the literature on imperfect corrective pricing. Its contribution is narrower. Drawing on Goffman's account of audiences and front-stage performance, read together with Veblen's account of status emulation, it distinguishes four channels through which consumption can generate positional effects: possession, display, audience response and platform amplification. It argues that digital visibility mainly alters the last three. It then extends the targeting literature to cases in which the status signal is partly produced or circulated without a taxable purchase—through display, rental, borrowing or a simulated impression of ownership—and specifies the conditions under which a purchase base nonetheless remains a reasonable proxy. Finally, it organises the normative and practical issues raised by corrective taxation of positional consumption into six assessment questions, which it applies to purchase-based levies, a broad progressive consumption tax and selected non-tax instruments.

**Türkçe açıklama:** Paragraf neyin yerleşik olduğunu baştan kabul eder. Katkıyı üç dar unsura indirir: (1) dört kanal ayrımı ve dijital görünürlüğün bunlardan hangilerini değiştirdiği; (2) hedefleme literatürünün satın almadan bağımsız sinyal vakalarına uzatılması ve satın alma tabanının hâlâ işe yaradığı koşullar; (3) altı değerlendirme sorusu.

---

## 5. Kuramsal önermeler (revize)

Önermeler **ampirik bulgu değildir**; ileride test edilebilecek koşullu ifadelerdir.

| # | İngilizce önerme | Türkçe özet | Dayanak (özet düzeyi) |
|---|---|---|---|
| **P1** | Digital visibility can extend the reach and persistence of consumption displays and thereby amplify positional comparisons; whether this raises positional externalities depends on audience composition, mode of use and type of envy, and positional effects also arise without display. | Dijital görünürlük sergilemenin erişimini ve kalıcılığını artırarak karşılaştırmayı büyütebilir. Bunun dışsallığı artırıp artırmadığı izleyiciye, kullanım biçimine ve kıskançlık türüne bağlıdır. Konumsal etkiler sergileme olmadan da oluşur. | Marwick ve boyd 2011; Braghieri vd. 2022; Banuri ve Nguyen 2023; Meier vd. 2020; Orben ve Przybylski 2019; Perez-Truglia 2020 |
| **P2** | The targeting power of a purchase base declines as (a) the correlation between purchase and display weakens, (b) non-purchase routes to the status signal become cheap, and (c) the signal's value depends more on audience size than on the good; it remains a reasonable proxy when goods are inherently visible and substitution is costly. | Satın alma tabanının hedefleme gücü; satın alma ile sergileme ilişkisi zayıfladıkça, satın alma dışı sinyal yolları ucuzladıkça ve sinyalin değeri maldan çok izleyici büyüklüğüne bağlandıkça azalır. Mal doğası gereği görünür ve ikame pahalıysa makul kalır. | Diamond 1973; Gauthier ve Henriet 2023; Jacobsen vd. 2020; Bardhi ve Eckhardt 2012; Wilcox vd. 2009; Heffetz 2011 |
| **P3** | Identifying a positional externality establishes a reason to consider correction, not its form; the case for a corrective tax depends on interactions with other distortions, heterogeneous positionality, measurability and normative assumptions about counting status losses. | Konumsal dışsallığı belirlemek düzeltmeyi düşünmek için bir neden verir, düzeltmenin biçimini değil. *Not: yerleşik bilgiyle uyumludur; çıkış noktası olarak sunulacak.* | Mill 1869 [1859] V; Aronsson ve Johansson-Stenman 2018, 2021; Aronsson vd. 2025 |
| **P4** | Broad bases such as a progressive consumption tax are less exposed to the decoupling of display from purchase than narrow levies on status goods, but they target positional effects less precisely; non-tax instruments act on amplification channels but face liberty, privacy and enforcement limits, so no instrument dominates unconditionally. | Geniş tabanlar ayrışmadan daha az etkilenir ama daha az hedeflidir. Vergi dışı araçlar büyütme kanallarını hedefler ama kendi sınırları vardır. Hiçbiri koşulsuz üstün değildir. | Frank 2008; Wendner ve Goulder 2008; Antinyan vd. 2020; Musiyiwa ve Jacobson 2023; Fernandes vd. 2014 |
| **P5** | Harms observed among those exposed to displays—such as debt—may combine positional externalities with internalities; where the internality component dominates, credit and consumer-protection instruments are better aligned than consumption taxes. | Sergilemeye maruz kalanlardaki zararlar (borç gibi) dışsallık ile içselliği birlikte içerebilir. İçsellik baskınsa kredi ve tüketici koruma araçları vergiden daha uyumludur. | Allcott vd. 2014; Wilcox ve Stephen 2013; Banuri ve Nguyen 2023; Agarwal vd. 2015; Coibion vd. 2020 (karşı kanıt) |

---

## 6. Kavram tanımları ve farkları

| Kavram | Çalışma tanımı | Neden ayrı tutulmalı | Dayanak |
|---|---|---|---|
| **Purchase** (satın alma) | Bir mal veya hizmetin sahipliğini aktaran vergiye tabi işlem | Satın alma tabanlı vergilerin tabanıdır | Gillitzer vd. 2017 |
| **Possession/ownership** (sahiplik) | Malın kişide bulunması; başkalarınca bilinmesi gerekmez | Pigou'nun "başkalarının sahip olmadığına sahip olma" arzusu sahipliğe dayanır | Pigou 1932 (birincil metin) |
| **Access** (erişim; kiralama, ödünç) | Sahiplik aktarılmadan kullanım | Sinyal sahiplik olmadan üretilebilir | Bardhi ve Eckhardt 2012; Pantano ve Stylos 2020 |
| **Display** (sergileme) | Tüketimin veya tüketim izleniminin bir izleyiciye sunulması | Aynı satın alma farklı yoğunlukta sergilenebilir | Han vd. 2010; Dinh ve Lee 2024 |
| **Simulated ownership** (sahiplik izlenimi) | Sahip olunmayan bir malın sahiplik izleniminin verilmesi (sahte ürün, anma, düzenlenmiş görüntü) | Sinyal tamamen işlem dışı olabilir | Wilcox vd. 2009; Wallace vd. 2020 |
| **Audience response** (izleyici tepkisi) | Sergilemenin izleyicide yarattığı karşılaştırma, kıskançlık, ilham, öykünme | Dışsallık izleyicide oluşur; tepkiler heterojendir | Festinger 1954; Lin ve Utz 2015 (yedek); Meier vd. 2020 |
| **Platform amplification** (platform büyütmesi) | Algoritmik sıralama ve dağıtımla sergilemenin erişiminin artırılması | Erişim, sergileyenin kararından kısmen bağımsızdır | Huszár vd. 2022; Hogan 2010 |
| **Digital visibility** (dijital görünürlük) | Sergilemenin dijital ortamda ulaştığı izleyicinin büyüklüğü, bileşimi ve kalıcılığı | Görünürlük bir sonuçtur; display + audience + amplification birleşimidir | Marwick ve boyd 2011 |
| **Luxury / conspicuous / positional consumption** | Lüks: gelir esnekliği yüksek, pahalı. Gösterişçi: görülmek üzere yapılan. Konumsal: değeri göreli sıraya bağlı. | Kesişir ama özdeş değildir | Eckhardt vd. 2015; Bellezza vd. 2017; Tyssedal 2026; Frank 2005 |
| **Positional externality** vs **internality** | Dışsallık: bir kişinin tüketimi başkasının göreli konumunu etkiler. İçsellik: kişinin kendi yanlılığı nedeniyle kendine verdiği zarar. | Farklı araçlar gerektirir; birlikte görülebilir | Allcott vd. 2014; O'Donoghue ve Rabin 2006 |

**Positional good tanımı üzerine not:** Tyssedal (2026, *Economics and Philosophy*) üç farklı kullanımı ayırır: Hirsch'in arzı sabit kıt malları, Frank'in göreli değerlendirilen malları ve Brighouse–Swift'in tanımı. Makale Frank tipi tanımı kullanacak, Hirsch tipi kıtlığı (eğitim, konum) kapsam dışı bırakacak ve bunu açıkça belirtecektir.

**Goffman köprüsü (daraltılmış):** Dramaturji makaleye üç şey katar:
1. Statü sinyalinin değerinin onu okuyan **izleyiciye** bağlı olduğunu açıklar (Berger ve Ward 2010; Han vd. 2010).
2. Sergilemenin, tüketimin hangi kısmının görüneceğine dair bir **seçim** olduğunu gösterir (sahne önü ve arkası; Eckhardt vd. 2015).
3. Dijital ortamda sergilerin kalıcı olduğunu ve platformların bunları **küratörlükle** düzenlediğini kavramsallaştırır (Hogan 2010).

Böylece sinyalleme kuramındaki "gözlemlenebilirlik" varsayımı (Ireland 1994; Bagwell ve Bernheim 1996), sosyolojik olarak içerik kazanan bir değişkene dönüşür. Goffman ve Veblen birincil metinden okunmadığı için doğrudan alıntı yapılmayacaktır. Sahne arkası "gerçek benlik" olarak sunulmayacaktır (Bullingham ve Vasconcelos 2013; Darr ve Doss 2022).

---

## 7. Değerlendirme soruları (K1–K6) — son hâli

**Statü:** "Proposed analytical assessment questions." Ölçek, endeks veya puan değildir. **Hiyerarşi yoktur;** sorular birlikte değerlendirilir ve sonuç gerekçeli bir yargı olarak yazılır.

| | Ad (İngilizce) | Değerlendirme sorusu | Kuramsal gerekçe | Ana karşı argüman | Değişiklik (v1→v2) |
|---|---|---|---|---|---|
| **K1** | **Equity: horizontal and distributional** | (a) Aynı işlemi yapan ama farklı dışsallık yaratanlara farklı vergi haklı mıdır? (b) Verginin yükü gelir dağılımında nereye düşer? | Kaplow (1989) yatay adaleti refah ve dikey adaletten türetir; Musgrave (1990) onu bağımsız norm sayar. Bu tartışma iki adalet sorusunu bir başlıkta ama ayrı alt sorular olarak sormayı savunulabilir kılar. Düzeltici vergilerin gerilemeli olabileceği: Allcott, Lockwood ve Taubinsky 2019. Transferle telafi: Hänsel vd. 2022. | Dışsallıkta farklı olanlar "eşit" değildir (Kaplow); gerilemeli etki transferle telafi edilebilir. | Dağılım açıkça eklendi; alt sorular ayrı yanıtlanacak. |
| **K2** | **Motive independence of the tax base** (v1: "motivational neutrality") | Vergi yükü, alıcının gözlemlenemeyen motivine başvurmadan tanımlanabilir mi? | Vergi hukuku malları gözlemlenebilir özelliklere göre sınıflandırır (Gillitzer vd. 2017). Aynı mal farklı işlevlerle alınır (Wilcox vd. 2009). Statü motivi öz bildirimde gizlenir (Johansson-Stenman ve Martinsson 2006; yalnız künye). | Vergi motivi değil davranışı (görünür sergilemeyi) hedefleyebilir. Bu durumda soru K4 ve K3'e kayar. | Ad yerleşik bir ilke gibi sunulmuyor; dar bir soru hâline getirildi. |
| **K3** | **Individual liberty and harm** | Sergileme başkasına hangi tür zarar verir (somut ekonomik zarar mı, göreli rahatsızlık mı)? Müdahale orantılı mıdır? | Mill (1869 [1859]) Bölüm I zarar ilkesi; Bölüm IV "definite damage" ve "constructive injury" ayrımı; Bölüm V rekabet pasajı ve uyarıcıların vergilendirilmesi (birincil metin). Karşı okuma: Frank 2008. Kendine zarar için paternalizm tartışması: Sunstein 2020; Thaler ve Sunstein 2003. | Somut ekonomik zarar varsa (Agarwal vd. 2020) müdahale meşrulaşır. | Değişmedi; Mill'in iki yönlü okunuşu açık. |
| **K4** | **Measurability and observability** | (a) Marjinal konumsal zarar güvenilir ölçülebilir mi? (b) Seçilen taban vergi idaresince makul maliyetle gözlemlenip denetlenebilir mi? | İkisi de bilgi kısıtıdır (Slemrod 1990). (a): Butera vd. 2022; Aronsson vd. 2025 (heterojen konumsallık). (b): Gillitzer vd. 2017. | Tam ölçüm gerekmez; yaklaşık vergi kazanımın bir kısmını sağlar (Jacobsen vd. 2020). | İki alt soru ayrıldı; (b) ile K6'nın örtüşmesi açıkça belirtildi. |
| **K5** | **Causal contribution and responsibility** | (a) Etkiyi kim üretir ve kim büyütür: tüketici, izleyici, platform, reklamveren? (b) Maliyeti kim üstlenmelidir? | (a) Huszár vd. 2022; Abidin 2016; Bursztyn vd. 2025 (platform düzeyinde dışsallık). (b) Coase 1960 (zararın karşılıklılığı); Fleurbaey ve Maniquet 2018 (sorumluluk duyarlı adalet). | Nedensel katkı normatif sorumluluğu belirlemez; izleyicinin içselliği (Wilcox ve Stephen 2013) sergileyenin sorumluluğunu azaltabilir. | Nedensellik ve sorumluluk ayrıldı. |
| **K6** | **Instrument–target alignment** | Taban, dışsallığın gözlemlenen kanalını ne ölçüde temsil ediyor? | Tinbergen (1952; okunmadı); Diamond 1973; Kopczuk 2003; Allcott vd. 2014; Gauthier ve Henriet 2023; Jacobsen vd. 2020. | Satın alma ile sergileme yüksek korelasyonluysa taban yeterlidir (P2). | Değişmedi; "eşik" etiketi kaldırıldı. |

**Örtüşme ve gerilimler** (hiyerarşi değil, birlikte okunma rehberi):

| Çift | İlişki |
|---|---|
| K4(b) ↔ K6 | Gözlemlenemeyen bir kanal hedeflenemez |
| K1(a) ↔ K6 | Daha iyi hedefleme, aynı işleme farklı yük demektir |
| K2 ↔ K3 | Motive dayalı vergi hem uygulanamaz hem ifade alanına müdahaledir |
| K5 ↔ K3 | Etki platformda büyüyorsa bireye vergi daha az orantılıdır |
| K3 ↔ K6 | Sergilemeyi doğrudan hedefleyen araçlar hizalamayı artırır ama özgürlük ve mahremiyet sorununu ağırlaştırır |

---

## 8. Dört vaka: koşullu analiz

**Statü:** Vakalar **belirli mekanizmaları yalıtan düşünce deneyleridir.** Sergileme olmadan dışsallık olmadığını iddia etmezler. Gerçek vergi mevzuatına ilişkin bir iddia içermezler; kiralama işleminin kendi vergi rejimi olabilir.

| Vaka | Yalıttığı mekanizma | Satın alma tabanının yakaladığı | Yine de oluşabilecek konumsal etki | Analitik katkı | Sınırlılık |
|---|---|---|---|---|---|
| **A** Satın alır, sergilemez | Sahiplik (sergileme yok) | İşlemin tamamı | Sahiplik bilinebilir; mal doğası gereği görünür olabilir; "sahip olma arzusu" (Pigou) | Satın alma tabanının sergilenmeyen tüketimi de vergilediğini gösterir (aşırı kapsama olasılığı) | "Sergilememe" nadir ve geçici olabilir; malın görünürlüğü kategoriye bağlıdır (Heffetz 2011) |
| **B** Satın alır, geniş kitleye sergiler | Sahiplik + sergileme + izleyici + platform büyütmesi | İşlemin tamamı; büyütme yakalanmaz | Kanalların toplamı | A ile karşılaştırıldığında aynı vergi, farklı etki: K1(a) ve K6 sorusu | Etkinin büyüklüğü izleyici tepkisine bağlıdır (P1 koşulları) |
| **C** Kiralar, sergiler | Satın almadan bağımsız sinyal üretimi | Kiralama işlemi kendi rejimine tabi olabilir; statü malı satın alma vergisi uygulanmaz | Sergileme ve izleyici kanalı B'ye benzer | P2(b): ikame yolu ucuzladıkça hedefleme azalır | Kiralama kısa süreli ve pahalı olabilir; kiralama motivleri statüyle sınırlı değildir (Pantano ve Stylos 2020) |
| **D** Sahip olmadan sahiplik izlenimi | İşlemsiz veya düşük maliyetli işlemle sinyal | Yok veya önemsiz | Etkisi belirsiz: yanıltıcı sinyal izleyicide karşılaştırma yaratabilir; ortaya çıkarsa sinyalin değerini düşürebilir | Taban–dışsallık ayrışmasının uç örneği | Yaygınlığı ve kalıcılığı bilinmiyor; aldatma ve hukuki boyut (K3) ayrı tartışma gerektirir |

**Hatırlatıcı (vaka değil, metinde bir cümle):** Sergileme ve satın alma olmadan da konumsal etkiler vardır; örneğin gelir bilgisinin görünürlüğü (Perez-Truglia 2020) ve komşu gelirleri (Agarwal vd. 2020). Bu nedenle satın alma tabanlı vergiler zaten konumsal etkilerin yalnızca bir kısmına dokunabilir.

---

## 9. Vergi ve seçilmiş vergi dışı araçların karşılaştırma planı

**İlke:** 12×6 tablo yerine 5 araç. Her araç için yalnızca kanıtın bulunduğu boyutlar verilecek. K1–K6 bağlantısı tabloda değil, metindeki 1–2 cümlede kurulacak.

| Araç | Hedeflediği kanal | Güçlü yanı (kaynak) | Sınırı (kaynak) |
|---|---|---|---|
| 1. Statü mallarına dar satın alma vergisi (lüks ve konumsal mal vergisi) | Satın alma ve sahiplik | Düzeltici rol (Hwang ve Nagac 2015); konumsal mallarda dar alan (Pigou 1932) | Ayrışma ve ikame (P2); Veblen etkisi (Bagwell ve Bernheim 1996); ifadesel amacın kırılganlığı (Kim 2023) |
| 2. Artan oranlı tüketim vergisi (geniş taban) | Toplam tüketim düzeyi | Ayrışmadan az etkilenir (Frank 2008); geniş vergiler zaten kısmen düzelticidir (Wendner ve Goulder 2008) | Hedefleme hassasiyeti düşük; kabul edilebilirlik sorunu (Da Silva vd. 2026); biçimsel tasarım (da Costa ve Santos 2023) |
| 3. Tüketici kredisi ve BNPL düzenlemesi | İçsellik ve borç kanalı (P5) | Kart düzenlemesinin etkinliği (Agarwal vd. 2015) | BNPL düzenleme boşluğu (Gerrans vd. 2022); karşı kanıt (Coibion vd. 2020) |
| 4. Influencer ve reklam açıklama yükümlülükleri; platform tasarımı | Büyütme ve izleyici kanalı | Platform düzeyindeki etki (Bursztyn vd. 2025; Huszár vd. 2022) | Açıklamaların sınırlı ve karışık etkisi (Cao ve Belo 2024); uyum ve denetim engelleri (Musiyiwa ve Jacobson 2023); yönetişim sorunu (Gorwa 2019) |
| 5. Davranışsal ve bilgi araçları (dürtme, finansal okuryazarlık) | İzleyici tepkisi ve içsellik | Ağ kapsamında dürtme etkili olabilir (Antinyan vd. 2020) | Finansal eğitimin zayıf ve sönümlenen etkisi (Fernandes vd. 2014) ile daha olumlu bulgu (Kaiser vd. 2022) arasındaki çelişki; kamuoyu desteği (Banerjee vd. 2021) |

**Paylaşıma doğrudan vergi** (tabloda değil): Tek paragrafta varsayımsal örnek olarak tartışılacak. Sorunları şunlardır: ifade özgürlüğü (K3), gözlemlenebilirlik ve mahremiyet (K4(b)), sorumluluğun platformla paylaşımı (K5). Öneri olarak sunulmayacak.

---

## 10. Bölüm planı ve kelime bütçesi

Hedef derginin kelime sınırının kaynakçayı içerip içermediği **bu oturumda doğrulanamadı.** Yazar yönergesi sayfaları (afee.net, tandfonline.com, cambridge.org, emerald.com) ağ politikası dışında kaldı. Web arama özetleri de bu dergiler için sınır vermedi. Bu nedenle iki bütçe veriliyor.

### Bütçe A — Kaynakça hariç (ana metin, özet, tablo ve şekil metinleri, dipnotlar dahil) ≤ 5.000

| Bölüm / alt bölüm | Kelime | Planlanan dergi makalesi sayısı (≈) |
|---|---|---|
| Abstract | 150 | — |
| 1 Introduction (sorun; yerleşik olanın kabulü; boşluk; RQ; katkı) | 450 | 8 |
| 2 Review approach (bütünleştirici tarama; kaynaklar, tarihler, sınırlar) | 180 | 0 |
| 3 Concepts and theory | 750 | 20 |
| — 3.1 Kavram ayrımları (satın alma, sahiplik, erişim, sergileme, görünürlük; positional good tanımları) | 250 | |
| — 3.2 Veblen–Goffman köprüsü (izleyici, sahne önü ve arkası, sergi) | 300 | |
| — 3.3 Karşılaştırma ve konumsal rekabet (Festinger, Duesenberry, Frank, Hopkins–Kornienko) | 200 | |
| 4 Digital visibility, positional effects and welfare | 700 | 28 |
| — 4.1 Dijital sahne ve platform büyütmesi | 220 | |
| — 4.2 Kanıt ve karşı kanıt (refah, karşılaştırma, borç) | 280 | |
| — 4.3 Dışsallık, içsellik ve normatif varsayımlar | 200 | |
| 5 Purchase bases and targeting | 750 | 20 |
| — 5.1 Pigou §13 ve hedefleme literatürü | 250 | |
| — 5.2 Dört vaka | 300 | |
| — 5.3 Satın alma tabanının makul kaldığı koşullar | 200 | |
| 6 Six assessment questions (K1–K6 ve gerilimler) | 650 | 20 |
| 7 Instruments compared (beş araç + paylaşım vergisi paragrafı) | 400 | 15 |
| 8 Conclusion (katkı, sınırlılık, gelecek çalışma: formel model ve H1–H3) | 220 | 2 |
| Tablo 1 (K1–K6: soru, gerekçe, karşı argüman) | 300 | — |
| Tablo 2 (5 araç × kanal, güçlü yan, sınır) | 220 | — |
| Şekil 1–2 başlıkları ve notları | 80 | — |
| Dipnotlar (en fazla) | 50 | — |
| **Toplam** | **4.900** | **≈ 85 farklı makale** (bölümler arası tekrarlar sayılmadan) |
| Kaynakça (ayrı) | ~2.100–2.300 | 85 makale + 9 kitap + 2 çalışma tebliği |

### Bütçe B — Kaynakça dahil toplam ≤ 5.000

- Kaynakça kaynak başına ortalama ~19 kelime tutuyor (künye alanlarından hesaplandı); cilt ve sayfa eklenince ~22 kelime.
- 70 makale, 9 kitap ve 2 çalışma tebliği yaklaşık **1.750–1.800 kelime** eder. Metne ~3.200 kelime kalır.

| Bölüm | Kelime |
|---|---|
| Abstract | 150 |
| 1 Introduction | 320 |
| 2 Review approach | 120 |
| 3 Concepts and theory | 520 |
| 4 Digital visibility and welfare | 480 |
| 5 Purchase bases and targeting | 520 |
| 6 Assessment questions (Tablo 1 sıkıştırılmış, metne gömülü) | 520 |
| 7 Instruments (Tablo 2 yok; metin içinde 5 araç) | 300 |
| 8 Conclusion | 150 |
| Tablo 1 + şekil başlıkları | 220 |
| **Metin toplamı** | **3.200** |
| Kaynakça (70 makale + 11 diğer) | ~1.800 |
| **Genel toplam** | **~5.000** |

**Uyarı:** Bütçe B'de 70 makale ~3.000 kelimelik metne dağılır; ortalama her ~43 kelimede bir yeni kaynak demektir. Bu, yüzeysel ve yığılmış atıf riskini ciddi biçimde artırır. Tablo 2 kaldırılmak zorundadır. **Öneri:** Sınır kaynakçayı içeriyorsa 70 makale hedefi yeniden düşünülmeli (karar listesi, madde 1).

### 70+ ve 35+ hedeflerinin dağılımı (Bütçe A)

Ayrıntı `v2_source_status.csv` dosyasında; dağılım betikle hesaplandı.

| Gösterge | Değer |
|---|---|
| Seçilen dergi makalesi (`include`) | 85 |
| — sayının yıl esası | Sayı (issue) yılı. Çevrim içi ilk yayın yılı farklı olabilir; örneğin Kim 2023'ün çevrim içi yılı 2022 |
| 2020–2026 yılına ait | **38** |
| Türe göre | 73 araştırma makalesi; 2 AER P&P yazısı (Frank 2005; Thaler ve Sunstein 2003); 2 kısa not; 2 meta-analiz; 1 davetli derleme (JEP); 1 JEL derlemesi; 1 kanıt derlemesi; 1 deneme (Marwick 2015); 1 kavramsal makale; 1 yorum (Kashdan ve Klein 2006) |
| Yalnız araştırma makaleleri sayılırsa | 73 (≥70 ✓); bunların **35'i** 2020–2026 (≥35 ✓, sınırda) |
| Dayanak düzeyi | 71 özet; 8 ikincil özet; 6 yalnız künye |
| Bölümlere göre atıf (bir kaynak birden fazla bölümde olabilir) | §1: 4 · §3: 15 · §4: 30 · §5: 21 · §6: 21 · §7: 15 |
| Güncel makalelerin yoğunlaştığı bölümler | §4 (dijital görünürlük ve kanıt) ve §7 (araçlar) |
| Klasik ve kuramsal kaynakların yoğunlaştığı bölümler | §3 ve §5 |

**Not:** 73 araştırma makalesinin 35'inin 2020 sonrası olması hedefi **sınırda** karşılıyor. Daha güvenli bir pay için §4 ve §7'de yedekteki 2020+ kaynaklardan bazıları (ör. Heliyon 2024, *JPBM* 2022, BMC 2024) kullanılabilir. Ancak bunların çoğu kesitsel anket çalışmasıdır ve yalnızca mekanizmanın olası olduğunu göstermek için uygundur.

---

## 11. Araştırmacı onayına sunulacak kararlar

Yalnızca araştırmacı kararı gerektirenler; diğer konular bu belgede gerekçeyle çözüldü.

1. **Hedef dergi ve kelime sınırının kapsamı.** Kaynakça sınıra dahilse (Bütçe B), 70 makale hedefi metni yüzeyselleştirir. İki seçenek var:
   - (a) Kaynakçanın sayılmadığı bir dergi seçilir ve 70+ korunur.
   - (b) Kaynakça dahil 5.000'de kalınır ve hedef ~40–45 makaleye indirilir.

   Hangi dergi(ler)in yönergesine bakılacağına siz karar vermelisiniz. Yönerge sayfalarına bu oturumda erişilemedi.
2. **Başlık.** 1 numara (önerilen) mı, Goffman metaforunu koruyan 2 numara mı?
3. **Tam metin erişimi.** Altı merkezi kaynak yalnız künye düzeyinde: Frank 1985, Bagwell ve Bernheim 1996, Buchanan ve Stubblebine 1962, Johansson-Stenman ve Martinsson 2006, Kaiser vd. 2022, da Costa ve Santos 2023. Bu kaynaklara ve Veblen ile Goffman metinlerine kurumsal erişiminizle ulaşıp PDF sağlayabilir misiniz? Sağlanamazsa bu kaynaklar yalnızca genel ana tezleriyle ve bu durum belirtilerek kullanılacak.
