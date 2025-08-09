# app/extractor_rulebased.py
import re
from typing import Dict, List
from decimal import Decimal

# basic regexes for high-precision fields
ISIN_RE = re.compile(r'\b[A-Z]{2}[A-Z0-9]{9}[0-9]\b')  # generic ISIN-ish
DATE_RE = re.compile(r'\b(?:\d{1,2}[\/\-]\d{1,2}[\/\-]\d{2,4})\b')
AMOUNT_RE = re.compile(r'\b(\d{1,3}(?:[,\d{3}])*(?:\.\d+)?\s*(?:mio|million|bn|billion|k|K|€|\$|INR|EUR|USD)?)\b', re.IGNORECASE)
TENOR_RE = re.compile(r'\b(\d+\s*(?:Y|y|M|m|YRS|yrs|years|months))\b')
RATE_RE = re.compile(r'((?:estr|Euribor|libor|SOFR|\brate\b)[\w\+\-\/\s]*\d+\s*bps|\d+\s*bps|\d+\.\d+\%|\d+\%)', re.IGNORECASE)

def extract_rule_based(text: str) -> Dict[str, List[str]]:
    out = {
        "ISIN": list(set(ISIN_RE.findall(text))),
        "DATES": list(set(DATE_RE.findall(text))),
        "AMOUNTS": list(set(m.group(1) for m in AMOUNT_RE.finditer(text))),
        "TENORS": list(set(TENOR_RE.findall(text))),
        "RATES": list(set(RATE_RE.findall(text))),
    }
    # Post-process amounts to normalize if needed (not implemented here)
    return out
