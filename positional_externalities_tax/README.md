# Digital Visibility, Positional Externalities and the Limits of Corrective Taxation

Kuramsal bir kamu maliyesi makalesi projesi. Proje şu literatürleri birleştirir:

- davranışsal kamu maliyesi
- kurumsal iktisat
- ekonomik sosyoloji
- refah iktisadı
- optimal vergileme

**Güncel durum:** Aşama 1 (literatür taraması, kaynak doğrulama, özgünlük analizi, araştırma tasarımı) tamamlandı. Araştırmacının onayı bekleniyor. Ayrıntı için `PROJECT_STATUS.md` dosyasına bakın.

## Dosya yapısı

| Yol | İçerik |
|---|---|
| `research/00_arastirma_tasarimi_ve_ozgunluk_raporu.md` | **Aşama 1 ana raporu (Türkçe):** katkı, başlıklar, araştırma soruları, önermeler, bölüm planı, onay gereken kararlar |
| `research/01_search_protocol.md` | Veri tabanları, arama dizgileri, tarihler, dahil etme ve dışlama ölçütleri, doğrulama düzeyleri |
| `research/02_literature_matrix.csv` | 175 doğrulanmış dergi makalesi + 3 çalışma tebliği; soru, yöntem, bulgu, vergi sonuçları, sınırlılık, makaleyle ilişki, doğrulama düzeyi |
| `research/03_verified_references.bib` | Doğrulanmış künyeler (makaleler + klasik kitaplar) |
| `research/04_theoretical_foundations.md` | Düşünürler, okunan birincil pasajlar (Mill, Pigou), kuramsal zincirin kanıt durumu |
| `research/05_research_gap_analysis.md` | Yedi özgünlük sorusu; üç kategoride özgünlük değerlendirmesi |
| `research/06_closest_studies_comparison.md` | En yakın 15 çalışmayla karşılaştırma |
| `research/07_conceptual_framework.md` | Kavram ayrımları, mekanizma, A–D vakaları, K1–K6 (CTSF), şekil ve tablo planı |
| `research/08_counterarguments.md` | 13 karşı argüman ve önermelere etkisi |
| `research/09_mathematical_extension_notes.md` | İleride kurulacak formel model için sözel notlar (makaleye girmeyecek) |
| `research/10_journal_selection.md` | Hedef dergiler (ön değerlendirme) |
| `reports/reference_audit.md` | Aşama 1 kaynak denetimi |
| `data/` | Arama kayıtları, aday listeleri, Crossref/OpenAlex ham kayıtları (`cache/`), doğrulanmış meta veriler, birincil metinler (`primary/`: Mill ve Pigou, Econlib) |
| `scripts/` | Arama, DOI çözümleme, künye çekme, matris ve bib üretimi |
| `manuscript/`, `figures/`, `tables/` | Aşama 2'de doldurulacak |

## Yeniden üretim

1. OpenAlex konu taraması:

   ```bash
   python3 scripts/oa_search.py data/search_hits.tsv "label|query|filter" ...
   ```

2. Başlık + ilk yazar ile DOI çözümleme:

   ```bash
   python3 scripts/resolve_titles.py data/candidates_known.tsv
   ```

3. Crossref künyesi ve özetlerin çekilmesi:

   ```bash
   python3 scripts/fetch_meta.py data/list_all.txt
   ```

4. Matris ve bib dosyalarının üretimi:

   ```bash
   python3 scripts/build_matrix_bib.py
   ```
