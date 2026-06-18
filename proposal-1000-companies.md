# Proposal: 1000 ICP-Qualified Companies in One Month
### DeepThought Business Analytics Internship — Submission by AMBRISH RAJ RS

---

## Goal

Build a verified, evidence-backed list of 1000 companies that match DeepThought's Federer ICP — Indian specialty manufacturers, Rs.50Cr-Rs.500Cr revenue, promoter-driven, differentiated product, technical or systems-thinking decision-maker, active growth signals, and demonstrated systems maturity — within 30 calendar days.

## Reality Check: The Math

From my Part A research, the effective yield was ~20% (A+B band passes from detailed profiles). The assignment estimates 30%. I'll plan for 25% yield to be realistic:

- **To get 1000 passes:** need ~4000 companies in the raw universe
- **After hard pre-filters (auto-DQ):** ~2500 survive
- **After AI-assisted scoring:** ~1400 first-pass qualified
- **After human QA:** ~1000 verified

```
Raw Universe (4000 companies)
    |
    | Hard pre-filters: revenue >500Cr, subsidiaries,
    | PE-owned, traders, no website, no activity
    |
    v
Screened Pool (2500)
    |
    | AI-assisted scoring (6 criteria, website scraping)
    |
    v
First-Pass Qualified (1400)
    |
    | Human QA: borderline review, evidence verification,
    | spot-check strong passes
    |
    v
Final Verified List (1000)
```

---

## Sourcing the Universe (Week 1)

The first week is purely about building the raw universe. No scoring yet — just names, websites, cities, and rough segment tags.

### Source 1: DSIR-Recognized R&D Units
- **What:** DSIR maintains a public directory of ~3000+ companies with recognized in-house R&D units. Available at dsir.gov.in as downloadable PDF/Excel.
- **Why it works:** DSIR recognition directly pre-signals C3 (R&D investment = differentiation) and C4 (someone technical set up the R&D unit). It filters for seriousness about innovation.
- **How:** Download the directory, parse by state and industry, filter to manufacturing companies in target segments and cities.
- **Expected yield:** 800-1000 companies after filtering to target cities + segments.
- **Limitation:** Skews older, established. Misses newer companies that haven't applied.

### Source 2: Expo Exhibitor Directories
- **What:** Industry expos publish exhibitor lists. Key expos:
  - CPHI India (pharma/chem) — 2000+ exhibitors
  - BioAsia Hyderabad (biotech)
  - Aero India (defence/aerospace)
  - IMTEX (machine tools)
  - PackEx (packaging machinery)
  - Agri Intex (agri-inputs)
  - MedTech India (medical devices)
  - India Chem (chemicals)
- **Why it works:** Exhibitors self-select for growth intent — paying Rs.2-10L for a booth signals C6 (active growth). Expo segments map directly to our industry baskets.
- **How:** Scrape exhibitor directories from expo websites (Python + BeautifulSoup/Playwright). Most publish name + website + segment. Check archived lists on Wayback Machine for past expos.
- **Expected yield:** 700-900 companies across 8-10 expos, after deduplication.
- **Limitation:** Biased toward companies that can afford booths. Misses bootstrapped MSMEs.

### Source 3: BSE SME / NSE Emerge Listed Companies
- **What:** BSE SME platform and NSE Emerge list small-cap manufacturing companies. Filter by sector.
- **Why it works:** Public financials (revenue immediately available), annual reports (leadership bios, facility details), and ownership data (promoter holding visible). Fastest to score accurately.
- **How:** Download BSE/NSE sector-wise company lists. Filter to: chemicals, pharma (non-generic), engineering, electronics, biotech, medical devices, agri-inputs. Use Screener.in queries for refined filtering.
- **Expected yield:** 400-500 companies in target segments and revenue band.
- **Limitation:** Only captures listed companies. Most MSMEs in this range are unlisted.

### Source 4: USFDA / EU-GMP / WHO-GMP Facility Lists
- **What:** USFDA publishes approved manufacturing facilities globally. EU-GMP and WHO-GMP prequalification lists are public.
- **Why it works:** Regulatory approval directly evidences E1 (manufacturer), C3 (differentiation), and C7 (systems maturity — you cannot pass USFDA without rigorous process systems). Triple signal in one source.
- **How:** Search USFDA facility database (fda.gov), filter to India, then to target segments and revenue range. Cross-reference with EU-GMP and WHO lists.
- **Expected yield:** 300-400 companies after filtering to MSME segment.
- **Limitation:** Heavy pharma/chem bias. Doesn't cover defence, agri, medtech well.

### Source 5: Industry Association Directories
- **What:** Member directories from:
  - IDMA (Indian Drug Manufacturers Association)
  - BDMA (Bulk Drug Manufacturers Association)
  - ACMA (Automotive Component Manufacturers Association — 850+ members)
  - ELCINA (Electronic Industries Association)
  - Seed Association of India
  - ABLE (Association of Biotechnology Led Enterprises)
  - AiMeD (Association of Indian Medical Device Industry)
- **Why it works:** Active membership signals an operating company in the segment. Directories include company size, product range, contact info, and sometimes certifications.
- **How:** Some directories are public (ACMA publishes online). Others need registration. Scrape or manually extract.
- **Expected yield:** 500-700 companies across 6-7 associations.
- **Limitation:** Heavy overlap with DSIR and expo lists. Deduplication is critical.

### Source 6: MCA / Tofler Data Mining
- **What:** Ministry of Corporate Affairs has data on all Indian companies — NIC code, paid-up capital, director details, registered address.
- **Why it works:** NIC codes filter to specific manufacturing sub-segments. Director names give decision-maker info. Paid-up capital provides a rough size proxy.
- **How:** Use Tofler's finder tool (or Antigravity for MCA data) to query by NIC code + city + capital range. Cross-reference with actual websites to filter out dormant/shell companies.
- **Expected yield:** 1000-1500 raw names, but ~40% will be dormant, too small, or misclassified.
- **Limitation:** Very noisy. NIC codes are self-reported. Requires heavy filtering. No website data.

### Source 7: LinkedIn Sales Navigator (Inverted Search)
- **What:** Instead of finding companies and checking if the DM is technical, find technical DMs and check if their company is a manufacturer.
- **Why it works:** Inverts the search — strong for C4 (Decision-Maker Quality). Find IIT/PhD/BITS alumni who are founders/MDs of manufacturing companies.
- **How:** Sales Navigator filters: Industry (manufacturing sub-sectors), company headcount (50-500), geography (target cities), seniority (owner, CXO, founder), education (IIT, NIT, BITS, IISc, PhD).
- **Expected yield:** 400-600 profiles → 300-400 unique companies.
- **Limitation:** LinkedIn data is self-reported. Indian MSME presence on LinkedIn is patchy.

### Source 8: State Industrial Development Corporation Databases
- **What:** MIDC (Maharashtra), TSIIC (Telangana), GIDC (Gujarat), KIADB (Karnataka), TIDCO (Tamil Nadu) maintain records of companies in their industrial areas.
- **Why it works:** Companies in MIDC/GIDC industrial areas are almost always manufacturers (you don't set up in an industrial estate to trade). Location data is precise.
- **How:** Access MIDC/GIDC company directories. Many are available through RTI requests or published online.
- **Expected yield:** 600-800 companies across 5 states.
- **Limitation:** Data format varies by state. Some require manual effort to extract.

### Week 1 Output
After deduplication across all 8 sources: **~4000 unique companies** with company name, city, and rough segment tag. ~65% will have website URLs. Remaining 35% need website discovery via automated Google search.

### Week 1 Tasks
| Day | Task |
|-----|------|
| 1-2 | Download and parse DSIR list, BSE/NSE SME lists, USFDA facility list. These are structured data — fastest to process. |
| 2-3 | Scrape exhibitor directories from 8-10 target expos. Build scraper scripts (Python + BeautifulSoup/Playwright). |
| 3-4 | Extract industry association directories (ACMA, IDMA, BDMA). Query MCA/Tofler for target NIC codes + cities. |
| 4-5 | LinkedIn Sales Navigator extraction. MIDC/GIDC database extraction. |
| 5-6 | Deduplicate master list. Fuzzy matching on company names ("ABC Pvt Ltd" vs "ABC Private Limited" vs "A.B.C. Pvt. Ltd."). |
| 6-7 | Website discovery for companies without URLs. Automated Google search: "{company name} {city} site:.com OR site:.in". |

---

## Automated ICP Scoring (Week 2-3)

### The Scraper

For each company with a website, scrape up to 8 pages:
- Homepage
- /about, /about-us, /about-company
- /leadership, /team, /management, /board
- /products, /services, /capabilities
- /news, /media, /press, /blog
- /careers, /jobs
- /contact, /contact-us
- /certifications, /quality, /accreditations

Concatenate to ~8K tokens max. Use Playwright (handles JavaScript-rendered sites) with a 10-second timeout per page. Respect robots.txt. Rotate user agents.

**Tech stack:** Python + Playwright for scraping, Claude Haiku for first-pass scoring, Claude Sonnet for borderline re-scoring.

### The Scoring Prompt

The LLM scoring prompt will include:
1. The full Federer ICP definition and scoring rubric (from the assignment)
2. Worked examples (Ananth Technologies = PASS, S&D Apparel = FAIL)
3. The scraped website content for the specific company
4. Instructions to output JSON with 8 fields: E1, E2, C3-C8 (each with score + evidence + confidence level)

Key prompt engineering decisions:
- **Calibration set:** Test on 20 manually-scored companies first. If accuracy < 80%, retune the prompt.
- **Confidence flags:** Each criterion gets a confidence level (high/medium/low). Low-confidence scores get flagged for human QA.
- **Anti-inflation rules:** Explicit instructions in the prompt: "ISO 9001 is NOT a C3 differentiator. ISO 9001 is baseline. Do not score it as Moderate or Strong for C3."

### The Pipeline

```python
for each company in universe:
    1. Scrape website (5-8 pages, ~8K tokens)
    2. Apply hard pre-filters:
       - No website found → REJECT
       - Website < 500 chars total → REJECT (placeholder site)
       - Company name contains "Trading/Imports/Distributors" → REJECT
       - Known revenue > Rs.500Cr → REJECT
    3. Send to Claude Haiku with ICP scoring prompt
    4. Parse JSON response: 8 criterion scores + verdict + evidence
    5. If verdict = "pass" AND total score 40-55 (borderline):
       → Re-score with Claude Sonnet
    6. If any criterion has confidence = "low":
       → Flag for human QA
    7. Store result in master spreadsheet
```

### Cost Estimate

| Component | Unit Cost | Volume | Total |
|-----------|-----------|--------|-------|
| Haiku first pass | Rs.0.40/company | 2500 companies | Rs.1,000 |
| Sonnet re-score (borderline ~25%) | Rs.3.50/company | 625 companies | Rs.2,188 |
| Scraping compute | Negligible (local machine) | — | Rs.0 |
| **Total AI cost** | | | **Rs.3,188** |

### Speed Estimate
- Scraping: ~30 sec/company × 2500 companies ÷ 4 parallel workers = ~5.2 hours
- Haiku scoring: ~3 sec/company × 2500 = ~2.1 hours
- Sonnet re-scoring: ~5 sec/company × 625 = ~0.9 hours
- **Total compute: ~8 hours**, spread across 2-3 days

### Week 2-3 Tasks
| Day | Task |
|-----|------|
| 8-9 | Build and test scraper on 30 companies. Debug edge cases (JS-heavy sites, redirects, rate limiting). |
| 10 | Build scoring pipeline: Haiku prompt, JSON parser, result storage. Test on 20-company calibration set. Tune if accuracy < 80%. |
| 11-14 | Run scraper on full universe (2500 companies, 4 parallel workers). |
| 15-17 | Run Haiku scoring on all scraped companies. |
| 17-18 | Run Sonnet re-scoring on borderline cases. |
| 19 | Compile first-pass results. Expected: ~1400 passes, ~350 flagged for QA. |

---

## Human QA (Week 3-4)

### Known AI Scoring Failure Modes

From my Part A experience, LLMs consistently fail on these patterns:

| Failure Mode | Description | Mitigation |
|-------------|-------------|------------|
| **C3 inflation** | LLM reads "ISO 9001" and scores C3 as Moderate. ISO 9001 is baseline, not a differentiator. | Explicit anti-inflation rule in prompt. Auto-flag if C3 evidence mentions only ISO 9001/14001. |
| **C4 false positives** | LLM infers "technical" from any engineering degree. A B.Tech from a tier-3 college running a commodity business ≠ a PhD from IISc running specialty biotech. | Prompt specifies: "C4 Strong requires PhD/IIT/IISc/BITS OR demonstrated systems thinking (ERP/costing models). B.Tech alone is Moderate at best." |
| **C6 stale growth** | LLM reads press articles from 2019 and scores C6 as Moderate. No activity in 5 years is a red flag, not a growth signal. | Auto-flag if C6 evidence references news older than 2024. |
| **CRO/service confusion** | Company website says "solutions" and "services" but actually manufactures. LLM takes language too literally. | Prompt includes: "Check the /products page. If they sell physical products with their own manufacturing, they are E1=PASS even if the About page uses 'solutions' language." |
| **Acquisition blind spot** | Company was independent 3 years ago but recently acquired. Website hasn't updated ownership info. | Cross-reference with VCCircle/ET acquisition databases. Auto-flag if company name appears in acquisition news. |

### QA Process

**Step 1: Auto-QA (Programmatic Flags)**
- Flag companies where all 6 scores are "high confidence" but total is exactly 40-50 → likely inflated borderlines
- Flag companies where C3 evidence only mentions ISO 9001/14001 → baseline cert, not differentiating
- Flag companies where C6 evidence references news older than 2024 → stale growth
- Flag companies where revenue data is missing → may be above Rs.500Cr or below Rs.50Cr

**Step 2: Human QA (Manual Review)**
- Review all ~350 flagged companies. Estimated: 3-4 minutes per company = ~20 hours total
- For each flagged company: open website, verify 2-3 key claims, adjust scores
- Accept, reject, or reclassify
- Spot-check 75 random "strong pass" companies (should mostly hold up — verify anyway)

**Step 3: Final Assembly**
- All strong_pass (expected ~700-800) → include
- QA-verified pass (expected ~300-400) → include
- All remaining borderline/unverified → exclude
- Target: **1000 verified companies**

### Week 3-4 Tasks
| Day | Task |
|-----|------|
| 19-20 | Run auto-QA flags. Separate flagged vs. clean pools. |
| 20-24 | Human QA on ~350 flagged companies (3 hours/day × 4 days). |
| 24-25 | Spot-check 75 random strong_pass companies. |
| 25-27 | Final assembly: merge clean strong_pass + QA-verified. Deduplicate. Verify count >= 1000. |
| 27-28 | Add personalization hooks for top 250 (priority outreach tier). Each hook = 1 specific, verifiable, recent fact about the company. |
| 28-29 | Format final deliverable: master CSV, summary dashboard, methodology doc. |
| 30 | Buffer day for overruns. |

---

## Weekly Summary

| Week | Focus | Key Output |
|------|-------|------------|
| **1** | Sourcing universe | 4000 company universe: names, cities, segment tags, websites |
| **2** | Scraping + AI scoring | All companies scraped and first-pass scored. ~1400 passes. |
| **3** | Re-scoring + QA | Borderlines re-scored. Human QA begins on flagged companies. |
| **4** | QA + final assembly | 1000 verified companies. Top 250 with personalization hooks. |

---

## Risk Mitigation

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| Yield lower than 25% | Medium | Need more raw universe | Expand: add 3-4 more expo lists, state industrial directories (MIDC, GIDC, TSIIC), Google Maps scraping of industrial areas. |
| Scraper blocked by websites | High (for ~10%) | Loss of data for some companies | Rotate user agents, add delays, use residential proxies. Fall back to manual research for high-priority blocked companies. |
| AI scoring accuracy < 80% | Medium | Too many false positives/negatives | Retune prompt on calibration set. Split into 2-step: Haiku for E1/E2/C5 (factual), Sonnet for C3/C4/C7 (judgment). |
| QA bottleneck (too many flags) | Medium | Time pressure in week 4 | Tighten auto-QA rules to reduce human load. Prioritize A-band candidates over C-band borderlines. |
| Deduplication errors | Low | Inflated count | Fuzzy matching (Levenshtein distance) + CIN matching for listed companies. Manual review of top 100 suspected duplicates. |
| Private company data gaps | High | C7/C8 scores uncertain | Acknowledge uncertainty with confidence flags. Offer to verify through direct outreach in follow-up phase. |

---

## Tools and Budget

| Tool | Purpose | Cost |
|------|---------|------|
| Claude Haiku API | First-pass ICP scoring (2500 companies) | ~Rs.1,000 |
| Claude Sonnet API | Borderline re-scoring (625 companies) | ~Rs.2,188 |
| Antigravity | MCA data extraction, company discovery, code assistance | Licence provided |
| Playwright + Python | Website scraping, automation | Free (open source) |
| GitHub Copilot | Code assistance for scraper and pipeline | Licence provided |
| LinkedIn Sales Navigator | DM discovery, company enrichment, C4 scoring | Licence provided |
| Screener.in | Listed company financial filtering | Free tier |
| Tofler / Zauba Corp | Private company financials, director data | Free tier + selective reports |
| Google Sheets / PostgreSQL | Master data storage and QA tracking | Free |
| **Total estimated cost** | | **~Rs.3,200** |

---

## What I Would Do Differently From Part A

Having done Part A manually, here's what I'd change for scale:

1. **Start with structured databases, not Google.** DSIR and BSE/NSE lists are pre-filtered for quality. Google gives you noise that wastes research time.

2. **Invest in the scoring prompt.** The LLM prompt for C3/C4/C7 scoring needs to be carefully calibrated with worked examples. Spending 2-3 hours perfecting the prompt saves 100+ hours of human QA.

3. **Build the deduplication pipeline early.** Company name matching is harder than it looks. "ABC Pvt Ltd" vs "A.B.C. Private Limited" vs "ABC (India) Pvt. Ltd." are all the same company. Solve this in Week 1, not Week 4.

4. **Track sources per company.** For every company in the final list, record which source(s) it came from. This tells you which sources have the best yield for future batches.

5. **Accept the 30% failure rate.** Trying to get every company to score above 60 is a waste of time. Budget for 70% of investigated companies being fails, and plan your time accordingly.

---

## Final Deliverable

1. **Master CSV** — 1000 companies, each with: name, website, city, segment, products, revenue band, decision-maker, E1-E2 gates, C3-C8 scores with evidence, overall Federer score, verdict, confidence flags
2. **Priority-250 list** — top 250 companies with personalization hooks ready for first-touch outreach
3. **Methodology document** — sources used, scraper architecture, scoring prompt, QA process, yield rates at each stage
4. **Code repository** — all scraping scripts, scoring pipeline, data processing notebooks, reproducible end-to-end
5. **Source analysis** — which sources contributed how many final companies (to inform future sourcing investment)
6. **Fail analysis** — common patterns in disqualified companies (to sharpen future pre-filters)

---

*Submitted as part of the DeepThought Business Analytics Internship assignment.*
