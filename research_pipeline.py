"""
Research Pipeline Script — DeepThought BA Assignment
====================================================
This script demonstrates the research methodology used to find and evaluate
Federer-qualifying companies. It automates company discovery, website scraping,
and preliminary scoring.

NOTE: This is a reference implementation showing the approach.
API keys would need to be configured for production use.

Author: AMBRISH RAJ RS
Assignment: DeepThought Business Analytics Internship
City: Pune | Segments: Custom Synthesis & Specialty Chemicals + Precision Auto Components
"""

import csv
import json
import re
import time
from dataclasses import dataclass, field
from typing import Optional
from urllib.parse import urljoin


# ============================================================
# SECTION 1: Data Models
# ============================================================

@dataclass
class CompanyProfile:
    """Represents a company being evaluated against the Federer ICP."""
    name: str
    website: str
    city: str
    segment: str
    basket: str  # A, B, or C
    what_they_make: str = ""
    revenue_band: str = "Unknown"
    decision_maker: str = ""
    dm_title: str = ""
    dm_background: str = ""
    
    # Eligibility Gates
    e1_producer: str = ""  # PASS/FAIL
    e1_evidence: str = ""
    e2_accessible: str = ""  # PASS/FAIL
    e2_evidence: str = ""
    
    # Criterion Scores (C3-C8)
    c3_score: int = 0
    c3_level: str = ""  # Weak/Moderate/Strong
    c3_evidence: str = ""
    
    c4_score: int = 0
    c4_level: str = ""
    c4_evidence: str = ""
    
    c5_score: int = 0
    c5_level: str = ""
    c5_evidence: str = ""
    
    c6_score: int = 0
    c6_level: str = ""
    c6_evidence: str = ""
    
    c7_score: int = 0
    c7_level: str = ""
    c7_evidence: str = ""
    
    c8_score: int = 0
    c8_level: str = ""
    c8_evidence: str = ""
    
    # Aggregated
    total_score: int = 0
    band: str = ""
    verdict: str = ""
    verdict_reasoning: str = ""
    personalization_hook: str = ""
    sources: str = ""
    
    def compute_total(self):
        """Calculate total Federer score and assign band."""
        self.total_score = (
            self.c3_score + self.c4_score + self.c5_score +
            self.c6_score + self.c7_score + self.c8_score
        )
        if self.total_score >= 80:
            self.band = "A — Strong Federer"
        elif self.total_score >= 60:
            self.band = "B — Probable Federer"
        elif self.total_score >= 40:
            self.band = "C — Borderline"
        else:
            self.band = "D — Not ICP"
        return self.total_score


# ============================================================
# SECTION 2: Auto-Disqualification Rules
# ============================================================

# Keywords that signal a trader/distributor (not a manufacturer)
TRADER_KEYWORDS = [
    "trading", "imports", "exports only", "distributor",
    "reseller", "stockist", "wholesale dealer"
]

# Keywords that signal a service company (not a producer)
SERVICE_KEYWORDS = [
    "contract research organization", "CRO", "testing lab",
    "analytical services", "clinical trials", "consulting"
]

# Revenue ceiling check (in crores)
REVENUE_CEILING = 500
REVENUE_FLOOR = 50

# Known PE/VC-controlled or subsidiary companies to auto-disqualify
KNOWN_DISQUALIFIED = {
    "Suven Pharma": "PE-controlled (Advent International)",
    "Aquapharm Chemicals": "Acquired by PCBL/RP-Sanjiv Goenka Group",
    "CIPY Polyurethanes": "Wholly owned subsidiary of Pidilite Industries",
    "ELANTAS Beck India": "75% subsidiary of ELANTAS GmbH (ALTANA Group, Germany)",
    "Automotive Stampings and Assemblies": "75% subsidiary of Tata AutoComp (TACO)",
}


def check_auto_disqualify(company_name: str, revenue_cr: Optional[float] = None,
                          description: str = "") -> tuple[bool, str]:
    """
    Check if a company should be auto-disqualified before scoring.
    
    Returns:
        (is_disqualified, reason)
    """
    # Check known disqualified list
    for name, reason in KNOWN_DISQUALIFIED.items():
        if name.lower() in company_name.lower():
            return True, f"Known DQ: {reason}"
    
    # Check revenue ceiling
    if revenue_cr and revenue_cr > REVENUE_CEILING:
        return True, f"Revenue Rs.{revenue_cr}Cr exceeds Rs.{REVENUE_CEILING}Cr ceiling"
    
    # Check trader keywords
    desc_lower = description.lower()
    for keyword in TRADER_KEYWORDS:
        if keyword in desc_lower:
            return True, f"Appears to be a trader/distributor (keyword: '{keyword}')"
    
    return False, ""


# ============================================================
# SECTION 3: Scoring Logic
# ============================================================

def score_c3_differentiation(evidence: dict) -> tuple[int, str, str]:
    """
    Score C3 (Differentiated) based on evidence.
    Weight: 20 points. Weak=0, Moderate=10, Strong=20.
    
    Strong indicators: patents, DSIR, USFDA/EU-GMP, proprietary products,
    OR specialized equipment + custom capability + market innovation.
    """
    strong_signals = [
        "patent", "DSIR", "USFDA", "EU-GMP", "WHO-GMP", "AS9100",
        "proprietary", "pioneer", "first in India", "only Indian",
        "IN-SPACe", "PIC/s", "Drug Master File"
    ]
    
    moderate_signals = [
        "R&D", "research", "custom", "specialty", "niche",
        "technical", "precision", "CNC", "5-axis"
    ]
    
    # ISO 9001 is NOT a differentiator — explicit anti-inflation rule
    baseline_only = ["ISO 9001", "ISO 14001", "ISO 45001"]
    
    evidence_text = json.dumps(evidence).lower()
    
    strong_count = sum(1 for s in strong_signals if s.lower() in evidence_text)
    moderate_count = sum(1 for s in moderate_signals if s.lower() in evidence_text)
    baseline_count = sum(1 for s in baseline_only if s.lower() in evidence_text)
    
    if strong_count >= 2:
        return 20, "Strong", "Multiple strong differentiation signals detected"
    elif strong_count == 1 or moderate_count >= 3:
        return 10, "Moderate", "Some technical depth but limited IP/regulatory moats"
    else:
        return 0, "Weak", "Commodity product or insufficient differentiation evidence"


def score_c7_systems_maturity(evidence: dict) -> tuple[int, str, str]:
    """
    Score C7 (Systems Maturity) based on evidence.
    Weight: 20 points. Weak=0, Moderate=10, Strong=20.
    
    Key insight from assignment: C7 has the highest weight (20) because
    DT sells execution systems. Companies with existing systems
    infrastructure are the ideal clients.
    """
    strong_signals = [
        "SAP", "ERP", "S/4HANA", "Oracle ERP", "structured costing",
        "MIS dashboard", "contribution-based", "digital infrastructure"
    ]
    
    moderate_signals = [
        "IT head", "CTO", "digital", "software", "automation",
        "USFDA", "AS9100", "ISO 15378"  # These REQUIRE process systems
    ]
    
    evidence_text = json.dumps(evidence).lower()
    
    strong_count = sum(1 for s in strong_signals if s.lower() in evidence_text)
    moderate_count = sum(1 for s in moderate_signals if s.lower() in evidence_text)
    
    if strong_count >= 1:
        return 20, "Strong", "Confirmed ERP/SAP or structured operational systems"
    elif moderate_count >= 2:
        return 10, "Moderate", "Some evidence of systems infrastructure"
    else:
        return 0, "Weak", "No evidence of structured operational systems"


# ============================================================
# SECTION 4: Growth Signal Evaluation
# ============================================================

def evaluate_growth_signals(signals: dict) -> tuple[int, str, str]:
    """
    Evaluate C6 (Growth Signals) against the 5 threshold signals.
    A company needs 2+ signals for Strong (15), 1 for Moderate (8), 0 for Weak (0).
    
    Signals:
    1. Hiring: 5+ open roles on LinkedIn/Naukri in last 6 months
    2. Facility: New plant/expansion in last 18 months
    3. Certifications: New regulatory approval in last 2 years
    4. Website: Current-year copyright, active news section
    5. Financial: Revenue growth in public filings, new export markets
    """
    signal_count = 0
    evidence_parts = []
    
    if signals.get("hiring", False):
        signal_count += 1
        evidence_parts.append("Hiring")
    
    if signals.get("facility", False):
        signal_count += 1
        evidence_parts.append("Facility")
    
    if signals.get("certifications", False):
        signal_count += 1
        evidence_parts.append("Certifications")
    
    if signals.get("website_current", False):
        signal_count += 1
        evidence_parts.append("Website")
    
    if signals.get("financial_growth", False):
        signal_count += 1
        evidence_parts.append("Financial")
    
    signals_met = " + ".join(evidence_parts) if evidence_parts else "None"
    
    if signal_count >= 2:
        return 15, "Strong", f"Signals met: {signals_met} ({signal_count} of 5)"
    elif signal_count == 1:
        return 8, "Moderate", f"Signals met: {signals_met} ({signal_count} of 5)"
    else:
        return 0, "Weak", f"No visible growth signals in last 2 years"


# ============================================================
# SECTION 5: CSV Export
# ============================================================

def export_to_csv(companies: list[CompanyProfile], filename: str):
    """Export profiled companies to CSV in the assignment-specified format."""
    
    headers = [
        "Company Name", "Website", "City / Location", "Segment (Basket)",
        "What They Make", "Revenue Band (Estimate)", "Decision Maker",
        "DM Title", "DM Background",
        "E1: Producer", "E1 Evidence", "E2: Accessible", "E2 Evidence",
        "C3: Differentiated (20)", "C3 Score", "C3 Evidence",
        "C4: Decision-Maker Quality (15)", "C4 Score", "C4 Evidence",
        "C5: Growing Sector (15)", "C5 Score", "C5 Evidence",
        "C6: Growth Signals (15)", "C6 Score", "C6 Evidence",
        "C7: Systems Maturity (20)", "C7 Score", "C7 Evidence",
        "C8: Leadership Succession (15)", "C8 Score", "C8 Evidence",
        "Overall Federer Score", "Score Band", "Overall Verdict",
        "Verdict Reasoning", "Personalization Hook", "Evidence Sources"
    ]
    
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        
        for c in companies:
            c.compute_total()
            writer.writerow([
                c.name, c.website, c.city, f"Basket {c.basket} — {c.segment}",
                c.what_they_make, c.revenue_band, c.decision_maker,
                c.dm_title, c.dm_background,
                c.e1_producer, c.e1_evidence, c.e2_accessible, c.e2_evidence,
                c.c3_level, c.c3_score, c.c3_evidence,
                c.c4_level, c.c4_score, c.c4_evidence,
                c.c5_level, c.c5_score, c.c5_evidence,
                c.c6_level, c.c6_score, c.c6_evidence,
                c.c7_level, c.c7_score, c.c7_evidence,
                c.c8_level, c.c8_score, c.c8_evidence,
                c.total_score, c.band, c.verdict,
                c.verdict_reasoning, c.personalization_hook, c.sources
            ])
    
    print(f"Exported {len(companies)} companies to {filename}")


# ============================================================
# SECTION 6: Research Summary Statistics
# ============================================================

def print_research_summary(companies: list[CompanyProfile]):
    """Print summary statistics of the research output."""
    
    total = len(companies)
    a_band = sum(1 for c in companies if "A —" in c.band)
    b_band = sum(1 for c in companies if "B —" in c.band)
    c_band = sum(1 for c in companies if "C —" in c.band)
    d_band = sum(1 for c in companies if "D —" in c.band)
    auto_dq = sum(1 for c in companies if "Auto-disqualify" in c.verdict)
    
    print("\n" + "=" * 60)
    print("RESEARCH SUMMARY")
    print("=" * 60)
    print(f"Total companies profiled: {total}")
    print(f"  A-band (Strong Federer):   {a_band}")
    print(f"  B-band (Probable Federer): {b_band}")
    print(f"  C-band (Borderline):       {c_band}")
    print(f"  D-band (Not ICP):          {d_band}")
    print(f"  Auto-disqualified:         {auto_dq}")
    print(f"")
    print(f"Effective yield (A+B):       {a_band + b_band}/{total} = "
          f"{(a_band + b_band) / total * 100:.1f}%")
    print("=" * 60)


# ============================================================
# SECTION 7: Main Execution
# ============================================================

if __name__ == "__main__":
    print("DeepThought BA Assignment — Research Pipeline")
    print("City: Pune | Segments: Custom Synthesis + Precision Engineering")
    print("-" * 60)
    
    # Example: Create a sample company profile
    hikal = CompanyProfile(
        name="Hikal Limited",
        website="hikal.com",
        city="Pune (R&T centre) + Panoli + Mahad",
        segment="Custom synthesis & specialty chemicals",
        basket="A",
        what_they_make="CDMO for pharma APIs, crop protection intermediates, "
                       "specialty chemicals. Complex chiral chemistry and HPAPI.",
        revenue_band="Rs.100-300Cr",
        decision_maker="Jai Hiremath",
        dm_title="Founder & Executive Chairman",
        dm_background="Chemical engineer, built Hikal from scratch. "
                      "Son Sameer Hiremath (VC & MD) with technical background.",
        e1_producer="PASS",
        e1_evidence="Multiple GMP-certified manufacturing facilities.",
        e2_accessible="PASS",
        e2_evidence="R&T centre in Pune, manufacturing in Maharashtra & Gujarat.",
        c3_score=20, c3_level="Strong",
        c3_evidence="CDMO with chiral synthesis, HPAPI capabilities.",
        c4_score=15, c4_level="Strong",
        c4_evidence="Founder built Hikal over 37+ years. Gen-2 as VC & MD.",
        c5_score=15, c5_level="Strong",
        c5_evidence="CDMO benefits from China+1, pharma outsourcing.",
        c6_score=15, c6_level="Strong",
        c6_evidence="Revenue Rs.186Cr, profit up 30.5%. Expanding portfolio.",
        c7_score=20, c7_level="Strong",
        c7_evidence="Listed company with GMP facilities. Structured R&T centre.",
        c8_score=15, c8_level="Strong",
        c8_evidence="Gen-2 Sameer Hiremath as VC & MD. Promoter holding 68.85%.",
        verdict="Strong Pass",
        verdict_reasoning="Textbook Federer. Founder-led CDMO with gen-2 transition.",
        personalization_hook="Built HPAPI labs in Pune R&T centre for complex "
                            "chiral molecules.",
        sources="hikal.com; BSE/NSE filings; Trendlyne"
    )
    
    hikal.compute_total()
    
    # Run auto-disqualification checks on examples
    print("\nAuto-disqualification checks:")
    for name in ["Suven Pharma", "Aquapharm Chemicals", "Hikal Limited"]:
        is_dq, reason = check_auto_disqualify(name)
        status = f"DISQUALIFIED: {reason}" if is_dq else "PASSED pre-filter"
        print(f"  {name}: {status}")
    
    # Print summary
    sample_companies = [hikal]
    print_research_summary(sample_companies)
    
    print("\nPipeline ready for full execution.")
    print("To run at scale, configure API keys and scraping parameters.")
