"""Build research/v2_source_status.csv: publication-type classification, evidence basis and v2 selection with
section and function for every verified source (Stage-1 matrix + v2 additions + working papers + books).
Nothing is overwritten from Stage 1; this is a new file. Usage: python3 scripts/v2_source_status.py"""
import csv, json, re, sys, collections
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from matrix_content import M, WP
meta = json.load(open(ROOT / "data/meta_list_all.json")); meta.update(json.load(open(ROOT / "data/meta_list_v2.json")))
nod = json.load(open(ROOT / "data/meta_nodoi.json"))
dois = dict(l.rstrip("\n").split("\t") for f in ("list_all.txt", "list_v2.txt") for l in open(ROOT / "data" / f))
WEB = {"wendner2008", "frank2008", "eckerstorfer2013", "ireland1994", "odonoghue2006", "allcott2014", "kashdan2006", "jebo2022borrow"}

# Publication-type classification (judgement from venue and Crossref metadata; peer-review status of individual items
# was not verified with the journals).
TYPE = {
 "frank2005": "proceedings paper (AER Papers & Proceedings)", "thaler2003": "proceedings paper (AER Papers & Proceedings)",
 "chetty2015": "lecture/proceedings (AER Papers & Proceedings, Ely Lecture)", "camerer2003": "law review article (student-edited, not peer reviewed)",
 "allcott2019jep": "invited survey article (JEP)", "slemrod1990": "invited survey article (JEP)", "clark2008": "survey article (JEL)",
 "lusardi2014": "survey article (JEL)", "fleurbaey2018": "survey article (JEL)", "mishan1971": "survey article (JEL)", "truyts2010": "survey article",
 "bursztyn2017": "review article (Annual Review)", "appel2016": "review article (Current Opinion)", "verduyn2020": "review article (Current Opinion)",
 "wps2021": "commentary/letter (World Psychiatry, 2 pages)", "kashdan2006": "comment (Econ Journal Watch)", "jpube2021note": "research note",
 "kopczuk2003": "research note (Economics Letters)", "econlet2020pct": "research note (Economics Letters)", "ae_letters2020": "research note (Applied Economics Letters)",
 "marwick2015": "essay (Public Culture)", "gorwa2019": "conceptual article", "ipr2019": "conceptual article", "dworkin1972": "philosophy article",
 "jbpa2021": "evidence review", "fernandes2014": "meta-analysis", "kaiser2022": "meta-analysis", "dupor2003": "short paper (AER)",
}
# v2 selection: key -> (section, function). Sections: 1 Intro, 2 Method, 3 Foundations, 4 Visibility & welfare,
# 5 Tax base & targeting, 6 Assessment questions (K1-K6), 7 Instruments, 8 Conclusion.
SEL = {
 # public-finance core
 "frank2008": ("1,6", "Harm-test reading of positional externalities; progressive consumption tax proposal (K3)"),
 "frank2005": ("3", "Expenditure arms race; domain-specific positionality"),
 "frank1985": ("3,5", "Observability as determinant of positional spending (metadata only)"),
 "kim2023": ("1,6", "Closest normative study: luxury-tax justifications and expressive argument (K3)"),
 "lungu2023": ("4", "Social effect operates through exposure, not own purchase"),
 "antinyan2020": ("7", "Experimental comparison of nudges and taxes for positional goods"),
 "dasilva2026": ("1,7", "Most recent study on progressive consumption tax and positional consumption; acceptance"),
 "hwang2015": ("5", "Differentiated positional-good taxes as corrective levies"),
 "wendner2008": ("5", "Broad taxes already partly corrective under status effects"),
 "eckerstorfer2014": ("5", "Positional goods taxed above status-free level in optimal tax mix"),
 "eckerstorfer2013": ("5", "Non-atmospheric externalities: identical purchases, different external effects"),
 "aronsson2018": ("4", "Whether envy enters social welfare changes tax rules less than expected"),
 "jpube2021note": ("5", "Corrective case can vanish under unemployment (P2)"),
 "oep2024": ("6", "Heterogeneous positionality and incentive compatibility (K4)"),
 "ireland1994": ("5", "Signal-limiting taxation (secondary abstract)"),
 "bagwell1996": ("5", "Veblen effects: price can strengthen signal (metadata only)"),
 "jinkins2016": ("7", "Structural evaluation of US luxury tax; small conspicuous motive"),
 "econmod2020": ("7", "Counterargument: existing taxes largely corrective"),
 "jpube2023pct": ("7", "Modern formal treatment of progressive consumption taxes (metadata only)"),
 # targeting / design
 "diamond1973": ("5", "Uniform price under heterogeneous externalities"),
 "kopczuk2003": ("5", "Principle of targeting"),
 "gauthier2023": ("5", "Anonymous taxes when damage varies by user (A–B analogue)"),
 "jacobsen2020": ("5,6", "Welfare cost of imperfect pricing; proxy still captures part of gains"),
 "fullerton2002": ("5", "Proxy taxes for unavailable externality base (metadata only)"),
 "gillitzer2017": ("5,6", "Line drawing by observable characteristics; tax-driven product redesign"),
 "allcott2014": ("4,5", "Externality vs internality; internality targeting principle"),
 "odonoghue2006": ("4", "Internality (self-control) rationale for sin taxes"),
 "allcott2019qje": ("6", "Regressivity of corrective commodity taxes (distributional question)"),
 "jebo2015housing": ("5", "Second-best indirect instruments when first-best base unavailable"),
 "baumol1972": ("6", "Measurement limits of Pigouvian taxation (metadata only)"),
 "slemrod1990": ("6", "Administrative cost as design determinant"),
 "keen2017": ("6", "Optimal tax administration"),
 "chetty2009": ("6", "Salience: tax signalling and visibility of taxes"),
 # equity, liberty, responsibility
 "kaplow1989": ("6", "Horizontal equity lacks independent principle (K1 con)"),
 "musgrave1990": ("6", "Horizontal equity as independent norm (K1 pro)"),
 "jeem2022he": ("6", "Horizontal heterogeneity handled by transfers rather than rates"),
 "fleurbaey2018": ("6", "Responsibility-sensitive fairness principles (K5)"),
 "camerer2003": ("6", "Asymmetric paternalism (K3)"),
 "sugden2008": ("6", "Anti-paternalist critique (metadata only)"),
 "bca2019": ("6", "Behavioural welfare economics; presumption for self-regarding choice"),
 "kashdan2006": ("6", "Critique of Frank's policy case"),
 "buchanan1962": ("1,6", "Pareto-relevant vs irrelevant externalities (metadata only)"),
 "coase1960": ("3,6", "Reciprocal nature of harm; institutional alternatives (K5)"),
 "brighouse2006": ("4", "Normative status of positional losses (metadata only)"),
 "ep2025hirsch": ("3", "Competing definitions of positional good (Hirsch vs Frank vs Brighouse–Swift)"),
 "johansson2006": ("6", "Unobservable/self-misreported status motives (K2; metadata only)"),
 "eastman1999": ("6", "Status consumption as individual difference (K2)"),
 "wilcox2009": ("5,6", "Counterfeit luxury and social-adjustive motives (case D; K2)"),
 # status, comparison, evidence
 "festinger1954": ("3", "Social comparison theory"),
 "frank2014": ("3", "Expenditure cascades; Duesenberry lineage"),
 "hopkins2004": ("4", "Rank-based status competition is zero-sum in status"),
 "luttmer2005": ("4", "Neighbours' earnings and well-being"),
 "clark2010": ("4", "Reference groups and comparison intensity"),
 "carlsson2007": ("4", "Positionality varies by domain"),
 "perez2020": ("4", "Visibility of others' incomes changes well-being gap (natural experiment)"),
 "agarwal2020": ("4", "Peers' income shocks raise borrowing and bankruptcy"),
 "coibion2020": ("4", "Counter-evidence: low-income households borrow less in unequal areas"),
 "jebo2022borrow": ("4,5", "Lab: spending and borrowing rise only when consumption is observable and signals status"),
 "degiorgi2020": ("4", "Consumption network effects among co-workers"),
 "aejmic2023": ("4,5", "Social comparison raises consumption; higher marginal cost can raise welfare"),
 "arrow2009": ("4", "Counter: intertemporal offsetting of rat race"),
 "grinblatt2008": ("4", "Counter: peer influence may be informational, not envy"),
 "charles2009": ("3", "Visible-good shares and reference-group income"),
 "heffetz2011": ("3,5", "Visibility predicts income elasticities"),
 "bursztyn2018": ("3,4", "Field evidence on status demand and positional externalities"),
 "butera2022": ("6", "Measuring and monetising social-image utility (K4)"),
 "postlewaite1998": ("4", "Instrumental vs intrinsic status concerns"),
 "bursztyn2017": ("3", "Social image concerns review"),
 # sociology / consumer research
 "trigg2001": ("3", "Veblen–Bourdieu synthesis (JEI)"),
 "leibenstein1950": ("3", "Bandwagon, snob, Veblen effects"),
 "han2010": ("3", "Brand prominence: same price, different display"),
 "berger2010": ("3", "Subtle signals read by insiders"),
 "eckhardt2015": ("3", "Decoupling luxury and conspicuousness"),
 "bellezza2017": ("3", "Non-purchase status signals (busyness)"),
 "bardhi2012": ("5", "Access-based consumption (case C)"),
 "pm2020rent": ("5", "Motivations for renting luxury (case C)"),
 "jbe2018virtue": ("5", "Virtual conspicuous consumption by mentioning brands on Facebook (case D-type)"),
 "jpbm2021": ("4", "Displayed experiences as status symbols on social media"),
 "jcr2020pivot": ("3", "Status display shifts to alternative domains under threat"),
 "jmm2022nothing": ("4,7", "Conspicuous signals can encourage anti-consumption (visibility not always pro-consumption)"),
 # digital
 "hogan2010": ("3", "Performances vs exhibitions; platform as curator"),
 "marwick2011": ("3,4", "Context collapse and imagined audience"),
 "davis2014": ("3", "Context collusion vs collision"),
 "bullingham2013": ("3", "Online selves largely re-create offline selves"),
 "jcmc2022finsta": ("3", "'Fake' accounts as backstage-like spaces (avoid front=fake)"),
 "marwick2015": ("4", "Luxury selfies and attention economy"),
 "abidin2016": ("4,6", "Influencer–user co-production of display (K5)"),
 "huszar2022": ("4,6", "Algorithmic amplification evidence (K5)"),
 "allcott2020": ("4", "Deactivation RCT: welfare effects of social media"),
 "braghieri2022": ("4", "Facebook rollout harmed mental health via comparison"),
 "bursztyn2025": ("4,6", "Non-user externalities; product-market traps"),
 "mosquera2020": ("4", "Counter: positive valuation of platform use"),
 "verduyn2020": ("4", "Review: passive use and comparison"),
 "orben2019": ("4", "Counter: small associations"),
 "meier2020": ("4", "Counter: upward comparison can inspire"),
 "lin2015": ("4", "Benign vs malicious envy; tie strength"),
 "wilcox2013": ("4", "Social network use, self-control and debt (internality)"),
 "sage2024": ("4,5", "Consumption-sharing as distinct behaviour from purchase"),
 "ejm2024": ("4", "Counter: social media can drive minimalism"),
 "heliyon2024": ("4", "Influencer exposure and conspicuous consumption (cross-sectional)"),
 "frl2026": ("4,7", "BNPL and social media and financial stress"),
 # instruments
 "fernandes2014": ("7", "Weak effects of financial education"),
 "kaiser2022": ("7", "Contrasting meta-analysis (metadata only)"),
 "agarwal2015": ("7", "Credit regulation effective (CARD Act)"),
 "ajm2021bnpl": ("7", "BNPL regulatory gap"),
 "boerman2017": ("7", "Limited effect of sponsorship disclosure"),
 "misq2024disc": ("7", "Field evidence on explicit disclosure"),
 "sms2023disc": ("7", "Enforcement barriers to disclosure rules"),
 "gorwa2019": ("7", "Platform governance concept"),
 "jbpa2021": ("7", "Public support for soft vs hard instruments"),
 "thaler2003": ("7", "Libertarian paternalism / nudges"),
}
CUT = set(['fullerton2002', 'jebo2015housing', 'baumol1972', 'keen2017', 'chetty2009', 'sugden2008', 'brighouse2006', 'clark2010', 'postlewaite1998', 'bursztyn2017', 'leibenstein1950', 'berger2010', 'jcr2020pivot', 'heliyon2024', 'davis2014', 'lin2015', 'charles2009', 'camerer2003', 'eckerstorfer2014', 'boerman2017', 'frank2014', 'eastman1999', 'luttmer2005', 'econmod2020', 'carlsson2007', 'verduyn2020'])  # moved to reserve in v2 to avoid stacked citations for the same claim
for _k in CUT: SEL.pop(_k, None)
rows = []
def year_of(m, n):
    return int(m.get("year") or n.get("year"))
keys = list(M.keys()) + [k for k in json.load(open(ROOT / "data/meta_list_v2.json"))]
for k in dict.fromkeys(keys):
    m = meta.get(k) or {}; n = nod.get(k) or {}
    if not (m or n): continue
    basis = "secondary abstract (web search)" if k in WEB else ("abstract" if m.get("abstract") else "bibliographic record only")
    ptype = TYPE.get(k, "research article (journal)")
    peer = "no" if "law review" in ptype or "commentary" in ptype else ("not standard (selected/invited)" if any(t in ptype for t in ("Proceedings", "invited", "Lecture")) else "presumed (journal; not individually verified)")
    sec, fn = SEL.get(k, ("", ""))
    status = "include" if k in SEL else "reserve"
    if k in {"fa2024"}: status = "exclude"
    au = "; ".join(m.get("authors") or n.get("authors") or [])
    rows.append(dict(key=k, authors=au, year=year_of(m, n), online_year=(m.get("issued") or [None])[0] if m.get("issued") else "",
                     title=re.sub(r"<[^>]+>", "", (m.get("title") or n.get("title") or "")).replace("\n", " "),
                     venue=re.sub(r"&amp;", "&", m.get("journal") or n.get("journal") or ""), doi=dois.get(k, ""),
                     publication_type=ptype, peer_review=peer, evidence_basis=basis, counts_as_journal_article="yes",
                     v2_status=status, v2_section=sec, v2_function=fn))
for k, (au, yr, ti, venue, st, find, rel) in WP.items():
    rows.append(dict(key=k, authors=au, year=yr, online_year="", title=ti, venue=venue, doi="", publication_type="working paper",
                     peer_review="no", evidence_basis="secondary abstract (web search)", counts_as_journal_article="no",
                     v2_status="include (as working paper)" if k in ("bastani2024", "ferrer2025") else "reserve", v2_section="1,5" if k == "bastani2024" else "4",
                     v2_function="Closest study: commodity taxation through status-signal channel with imperfect visibility" if k == "bastani2024" else "Visible inequality and spending" if k == "ferrer2025" else ""))
BOOKS = [("mill1859", "Mill, J. S.", 1859, "On Liberty", "primary text read (4th ed. 1869, Econlib): ch. I, IV, V", "1,3,6", "Harm principle; competition passage (ch. V); taxation of stimulants (ch. V)"),
         ("pigou1920", "Pigou, A. C.", 1920, "The Economics of Welfare", "primary text read (4th ed. 1932, Econlib): Part I ch. VIII; Part II ch. IX, XI §13", "1,3,5", "Social vs private net product; positional ('diamond') goods and their limited fiscal scope"),
         ("veblen1899", "Veblen, T.", 1899, "The Theory of the Leisure Class", "NOT read: Gutenberg unavailable (HTTP 503) on 30 Nov 2026", "3", "Conspicuous consumption, leisure, pecuniary emulation, invidious comparison"),
         ("goffman1959", "Goffman, E.", 1959, "The Presentation of Self in Everyday Life", "NOT read (in copyright; no access)", "3", "Front/back region, audience, impression management"),
         ("duesenberry1949", "Duesenberry, J. S.", 1949, "Income, Saving, and the Theory of Consumer Behavior", "NOT read", "3", "Relative income; demonstration effect"),
         ("tinbergen1952", "Tinbergen, J.", 1952, "On the Theory of Economic Policy", "NOT read", "5,6", "Targets and instruments"),
         ("hirsch1976", "Hirsch, F.", 1976, "Social Limits to Growth", "NOT read (concept via Tyssedal 2026)", "3", "Positional goods and social scarcity"),
         ("musgrave1959", "Musgrave, R. A.", 1959, "The Theory of Public Finance", "NOT read", "6", "Allocation vs distribution branches"),
         ("frank2011", "Frank, R. H.", 2011, "The Darwin Economy", "NOT read", "7", "Progressive consumption tax"),
         ("goffman1963", "Goffman, E.", 1963, "Stigma", "NOT read", "", "Optional; reserve"),
         ("bourdieu1984", "Bourdieu, P.", 1984, "Distinction", "NOT read (via Trigg 2001; Berger & Ward 2010)", "", "Reserve")]
for k, au, yr, ti, basis, sec, fn in BOOKS:
    rows.append(dict(key=k, authors=au, year=yr, online_year="", title=ti, venue="book", doi="", publication_type="book",
                     peer_review="n/a", evidence_basis=basis, counts_as_journal_article="no",
                     v2_status="include (as book)" if sec else "reserve", v2_section=sec, v2_function=fn))
with open(ROOT / "research/v2_source_status.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
inc = [r for r in rows if r["v2_status"] == "include"]
print("journal articles included:", len(inc), "| 2020-2026 (issue year):", sum(r["year"] >= 2020 for r in inc))
print("by type:", collections.Counter(r["publication_type"].split(" (")[0] for r in inc))
print("by basis:", collections.Counter(r["evidence_basis"] for r in inc))
print("peer review:", collections.Counter(r["peer_review"] for r in inc))
print("research articles 2020+:", sum(r["year"] >= 2020 and r["publication_type"].startswith("research article") for r in inc))
sec = collections.Counter(s for r in inc for s in r["v2_section"].split(","))
print("citations by section:", dict(sorted(sec.items())))
by_dec = collections.Counter((r["year"] // 10) * 10 for r in inc); print("by decade:", dict(sorted(by_dec.items())))
print("missing SEL keys:", [k for k in SEL if k not in {r['key'] for r in rows}])
