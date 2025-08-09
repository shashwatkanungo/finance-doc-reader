from .utils import extract_text_from_pdf_bytes, extract_text_from_docx_bytes, normalize_whitespace
from .extractor_rulebased import extract_rule_based
from .ner_model import extract_entities_with_model
import re

# Extra regex for currency detection
CURRENCY_RE = re.compile(r'\b(?:USD|EUR|INR|GBP|CAD|JPY|AUD)\b')

def clean_amounts(amounts):
    """Filter out years, very small numbers, and normalize formatting."""
    cleaned = []
    for amt in amounts:
        val = amt.replace(",", "").strip()
        # Skip years
        if re.match(r'^(19|20)\d{2}$', val):
            continue
        # Skip small ints unless followed by currency/unit
        if val.isdigit() and int(val) < 1000:
            continue
        cleaned.append(val)
    return list(set(cleaned))

def merge_subwords_and_filter(entities, min_score=0.80):
    """Merge subword tokens (##) and filter low scores."""
    merged = []
    current_text = ""
    current_scores = []

    for ent in entities:
        word = ent["text"]
        score = ent["score"]

        if word.startswith("##"):
            current_text += word[2:]
            current_scores.append(score)
        else:
            if current_text:
                avg_score = sum(current_scores) / len(current_scores)
                if avg_score >= min_score:
                    merged.append({"text": current_text, "score": avg_score})
            current_text = word
            current_scores = [score]

    if current_text:
        avg_score = sum(current_scores) / len(current_scores)
        if avg_score >= min_score:
            merged.append({"text": current_text, "score": avg_score})

    # Remove duplicates (case-insensitive)
    seen = set()
    final = []
    for m in merged:
        if m["text"].lower() not in seen:
            seen.add(m["text"].lower())
            final.append(m)
    return final

def map_model_entities(model_out):
    """Map raw model entities to cleaner categories."""
    mapped = {"organization": [], "person": [], "date": [], "money": [], "misc": []}
    for label, items in model_out.items():
        if label.upper() in ["ORG", "ORGANIZATION"]:
            mapped["organization"].extend([i["text"] for i in items])
        elif label.upper() in ["PER", "PERSON"]:
            mapped["person"].extend([i["text"] for i in items])
        elif label.upper() in ["DATE"]:
            mapped["date"].extend([i["text"] for i in items])
        elif label.upper() in ["MONEY"]:
            mapped["money"].extend([i["text"] for i in items])
        else:
            mapped["misc"].extend([i["text"] for i in items])
    return mapped

def process_file_upload(file_bytes: bytes, filename: str, mode: str = "hybrid"):
    # Extract text
    ext = filename.lower().split(".")[-1]
    if ext == "pdf":
        text = extract_text_from_pdf_bytes(file_bytes)
    elif ext in ("docx", "doc"):
        text = extract_text_from_docx_bytes(file_bytes)
    else:
        text = file_bytes.decode("utf-8", errors="ignore")

    text = normalize_whitespace(text)

    # Rule-based extraction
    rule_out = extract_rule_based(text)
    rule_out["AMOUNTS"] = clean_amounts(rule_out["AMOUNTS"])
    rule_out["CURRENCY"] = list(set(CURRENCY_RE.findall(text)))

    result = {"rule_based": rule_out}

    # Model-based extraction
    if mode in ("model", "hybrid"):
        model_out = extract_entities_with_model(text)
        # Merge subwords for each entity type
        for k in model_out:
            model_out[k] = merge_subwords_and_filter(model_out[k], min_score=0.80)
        mapped_entities = map_model_entities(model_out)
        result["model_based"] = mapped_entities

    return {
        "document": filename,
        "snippet": text[:1000],
        "entities": result
    }
