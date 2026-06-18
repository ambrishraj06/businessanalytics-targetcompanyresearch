# Question 2: The 1000-Company Proposal

I am going to be honest about something before I lay out this plan. When I first read "1000 companies in one month," my instinct was to think about volume. Scrape everything, score everything, ship a spreadsheet. That is the Type-A approach and it produces garbage.

The actual challenge is not finding 1000 names. I can get 10,000 company names in a day from MCA data and Tofler exports. The challenge is making sure each of those 1000 companies is genuinely Federer-qualified — meaning a real founder-led specialty manufacturer in the Rs 50 to 500 crore range that DT could actually sell to. That requires judgment at scale, which is where the interesting engineering problem lives.

Here is how I would do it.

---

## The Math (Being Realistic)

From my Part A work, I profiled 31 companies in detail for Pune. Six scored A-band or B-band. That is roughly a 20 percent pass rate. The assignment estimates 30 percent. I will plan for 25 percent because I would rather have capacity to spare than scramble in week four.

Working backwards from 1000:
- I need 4000 companies in my raw universe
- About 2500 survive hard pre-filters like revenue ceiling and subsidiary checks  
- AI-assisted scoring qualifies roughly 1400 on first pass
- Human QA knocks it down to 1000 verified companies

If my yield ends up being closer to 30 percent, I hit 1000 faster and spend the remaining time adding personalization hooks to the top 250. If the yield is lower than 20 percent, I go wider on sourcing. Either way, 4000 in the initial universe gives me enough cushion.

---

## Week 1: Build the Universe

The first week is purely about collecting company names, websites, cities, and rough segment tags. No scoring yet. Just raw material.

I would pull from these sources in this order, prioritizing structured data that is fast to process:

**Day 1 to 2:** Download and parse the DSIR recognized R&D units list, the BSE SME and NSE Emerge company listings, and the USFDA approved facility list for India. These three are structured data — Excel files or searchable databases — so I can process them in hours, not days. Expected yield: about 1500 companies after filtering to target segments and rough revenue band.

**Day 2 to 3:** Scrape exhibitor directories from eight to ten target expos. I would write a Python scraper using Playwright for JavaScript-heavy sites and BeautifulSoup for static pages. Key expos are CPHI India, BioAsia, Aero India, IMTEX, India Chem, and PackEx. Most publish exhibitor lists with company name and website. Expected yield: 700 to 900 companies after deduplication.

**Day 3 to 4:** Pull industry association member directories. ACMA for auto components has 850 plus members. IDMA and BDMA for pharma. ABLE for biotech. AiMeD for medical devices. Some are freely available online, others need a quick registration. Expected yield: 500 to 700 companies.

**Day 4 to 5:** Run LinkedIn Sales Navigator searches for technical founders of manufacturing companies across 15 target cities. Filter by education (IIT, NIT, BITS, PhD) and seniority (founder, owner, CXO). Also query MCA data via Tofler for specific NIC codes plus city combinations. And extract what I can from MIDC, GIDC, and TSIIC industrial estate directories. Expected yield: 600 to 800 companies across all three.

**Day 5 to 6:** Deduplication. This is more important than people realize. The same company will appear as "ABC Pvt Ltd" in DSIR, "A.B.C. Private Limited" in BSE, and "ABC (India) Pvt. Ltd." on LinkedIn. I would use fuzzy string matching with Levenshtein distance to catch these duplicates, plus CIN matching for listed companies where both DSIR and BSE have the corporate identity number.

**Day 6 to 7:** Website discovery for companies that came in without URLs. Automated Google search using the pattern "company name city site:.com OR site:.in" to find websites. Companies with no discoverable website get flagged — not discarded, because some genuine manufacturers in MIDC estates simply do not have a website.

**End of Week 1 output:** Approximately 4000 unique companies with name, city, website (where available), and rough segment tag. About 65 percent will have website URLs. The rest need manual enrichment or direct outreach later.

---

## Week 2 to 3: Scrape and Score

This is where AI does the heavy lifting, but the quality of the output depends entirely on how well I design the scoring pipeline.

### The Scraper

For every company with a website, I would scrape up to eight pages: homepage, about page, leadership or team page, products or capabilities page, news or press page, careers page, contact page, and certifications or quality page. I would use Playwright because many Indian manufacturing websites are built with older JavaScript frameworks that require a real browser to render. Ten second timeout per page. Respect robots.txt. Rotate user agents to avoid blocks. Concatenate everything into a single text blob of roughly 8000 tokens per company.

### The Scoring Prompt

This is the part that makes or breaks the whole pipeline. I would send each company's scraped website content to Claude Haiku with a carefully constructed scoring prompt that includes the full Federer ICP definition, worked examples of a pass and a fail (Ananth Technologies as the pass, S&D Apparel as the fail, straight from the assignment), and explicit anti-inflation rules.

The anti-inflation rules matter because LLMs have a tendency to be generous. Here are the specific calibration rules I would bake into the prompt based on patterns I noticed during Part A:

ISO 9001 is baseline. It is not a differentiator. If C3 evidence mentions only ISO 9001 or ISO 14001, score C3 as Weak. A company needs patents, DSIR recognition, USFDA approval, or genuinely proprietary products to score Strong on C3.

A B.Tech degree from a tier three college does not make a decision-maker "technical" in the Federer sense. C4 Strong requires demonstrated systems thinking — PhD, IIT or IISc pedigree, or evidence that the founder has implemented structured operational practices like ERP or contribution-based costing. B.Tech alone is Moderate at best.

Growth signals must be recent. Press articles from 2019 are not evidence of current growth momentum. If C6 evidence references news older than 2024, auto-flag for human review.

### The Two-Pass Scoring Architecture

**First pass with Claude Haiku:** Score all 2500 companies. Haiku is fast and cheap — roughly 40 paisa per company, so the full first pass costs about Rs 1000. Each company gets a JSON output with scores for E1, E2, and C3 through C8, plus evidence text and a confidence flag (high, medium, or low) for each criterion.

**Second pass with Claude Sonnet for borderlines:** Any company that scores between 40 and 55 total (the borderline C-band) gets re-scored with Sonnet, which has better judgment on ambiguous cases. This will be roughly 25 percent of the first-pass pool, so about 625 companies at approximately Rs 3.50 each, costing around Rs 2200. Sonnet will either upgrade them to B-band or confirm them as not qualifying.

**Speed estimate:** Scraping takes about 30 seconds per company with 4 parallel workers, so roughly 5 hours for 2500 companies. Haiku scoring runs in about 3 seconds per company, so 2 hours total. Sonnet re-scoring takes about 5 seconds per company for 625 borderlines, so under an hour. Total compute time is about 8 hours, spread across two to three working days.

---

## Week 3 to 4: Quality Control

This is where most people would cut corners. I will not, because false positives destroy credibility. If DT's sales team reaches out to a company from my list and discovers it was acquired by Pidilite two years ago, the entire list loses trust. One bad entry undermines fifty good ones.

### Known AI Failure Modes I Would Watch For

I ran into these patterns during Part A and they will absolutely recur at scale:

**Acquisition blind spots.** The company website still shows the original founder's name but the company was acquired eighteen months ago. The AI reads the website and sees a promoter-driven specialty manufacturer. It is wrong. The company is now a subsidiary of a large group and no longer fits the ICP. Mitigation: cross-reference every A-band and B-band pass against VCCircle and Economic Times acquisition databases. Auto-flag any company name that appears in M&A news from the last three years.

**CRO versus manufacturer confusion.** Many Indian pharma companies describe themselves as providing "solutions" and "services" but actually manufacture physical products. The AI takes the language too literally and fails them on E1. Mitigation: include an explicit instruction in the prompt — "Check the products page. If they sell physical products manufactured in their own facility, they are E1 PASS even if the about page uses services language."

**Revenue data absence.** For private companies, the AI often cannot determine revenue band. It scores C6 as "unknown" and passes the company with an incomplete profile. Mitigation: auto-flag any company where revenue band is listed as unknown or not available. These get routed to human QA where I manually check Tracxn or Tofler.

### The QA Process

**Automated flags (Day 19 to 20):** Script runs through all scored companies and flags four types: companies where all six scores are high-confidence pass but total is exactly 40 to 50 (suspiciously borderline), companies where C3 evidence only mentions ISO certifications (inflation risk), companies where C6 evidence references news older than 2024 (stale), and companies where revenue data is missing (needs verification). Expected: about 350 flagged companies.

**Human review (Day 20 to 24):** I go through all 350 flagged companies manually. For each one: open the website, verify two to three key claims, adjust scores up or down, accept or reject. This takes about 3 to 4 minutes per company, so roughly 20 hours total, which I would spread across 4 days at 5 hours per day.

**Spot-check of clean passes (Day 24 to 25):** Randomly sample 75 companies from the unflagged strong-pass pool. These should hold up. If more than 10 percent fail on spot-check, there is a systematic problem in the scoring prompt and I need to recalibrate and re-run.

**Final assembly (Day 25 to 28):** Merge clean strong-pass pool with QA-verified companies. Deduplicate one final time. Verify total count is at or above 1000. For the top 250 companies (highest Federer scores), write a personalization hook — one specific, verifiable, recent fact about the company that a sales rep could use in a first-touch email.

**Day 29 to 30:** Buffer. Something always goes wrong. Scrapers break, APIs hit rate limits, a batch of companies turns out to be in the wrong segment. Two buffer days keep the deadline safe.

---

## What The Final Deliverable Looks Like

It is not just a spreadsheet with 1000 rows. That would be the Type-A output.

Here is what I would deliver:

**Master CSV.** 1000 companies, each with name, website, city, segment, products, revenue band, decision-maker name and title, E1 and E2 gate status, C3 through C8 scores with evidence text, overall Federer score, verdict (pass or borderline), and confidence flags.

**Priority 250 list.** The top 250 companies ranked by Federer score, each with a personalization hook ready for first-touch outreach. These are the companies where DT should call first.

**Source analysis.** Which sourcing channels produced which companies in the final 1000. This tells DT where to invest in future sourcing — if DSIR produces 300 qualified companies while expo directories only produce 80, that changes the sourcing strategy for the next batch.

**Fail analysis.** The top patterns in disqualified companies. If 40 percent of fails are due to acquisition by a larger group, that is a market insight about consolidation trends in Indian specialty manufacturing.

**Code repository.** All scraping scripts, scoring pipeline code, QA flagging logic, and deduplication utilities. Fully documented and reproducible so the next person can run the same pipeline on a different city or segment without starting from scratch.

---

## What I Would Do Differently Knowing What I Know Now

After doing Part A manually, three things became clear:

First, start with structured databases instead of Google. I spent too much time in Part A chasing Google search results that led to companies that were too large, too small, or already acquired. DSIR and BSE lists are pre-filtered for quality and save hours of wasted research time.

Second, invest heavily in the scoring prompt. The LLM prompt for C3 and C4 and C7 scoring needs careful calibration with real worked examples. I would spend two to three hours perfecting the prompt on a calibration set of 20 companies before running it at scale. That upfront investment pays for itself a hundred times over in reduced human QA downstream.

Third, build the deduplication pipeline on day one, not day twenty-five. Company name matching in India is a nightmare. The same company appears as five different text strings across different databases. Solving this early prevents inflated counts and wasted scoring runs on duplicates.

---

## Budget

Total estimated AI cost for the entire pipeline: approximately Rs 3200. That is it. Haiku scoring costs about Rs 1000. Sonnet re-scoring costs about Rs 2200. Scraping runs on a local machine for free. Everything else is publicly available data and manual effort.

The constraint is not money. It is judgment — knowing which companies are genuinely Federer-qualified versus which ones just look like it from a website scrape. That judgment comes from understanding the ICP deeply enough to encode it into a scoring prompt that produces reliable results at scale. That is the hard part, and it is what I spent most of my time on during Part A.
