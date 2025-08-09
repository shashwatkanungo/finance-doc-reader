from transformers import pipeline
from typing import List, Dict

# Initialize the pipeline once
_NER_PIPELINE = None

def get_ner_pipeline(model_name: str = "dslim/bert-base-NER"):
    global _NER_PIPELINE
    if _NER_PIPELINE is None:
        _NER_PIPELINE = pipeline("ner", model=model_name, grouped_entities=True)
    return _NER_PIPELINE

def extract_entities_with_model(text: str, model_name: str = "dslim/bert-base-NER"):
    ner = get_ner_pipeline(model_name)
    raw = ner(text)
    # raw is list of dicts with 'entity_group', 'score', 'word'
    out = {}
    for item in raw:
        grp = item.get("entity_group", item.get("entity"))
        out.setdefault(grp, []).append({"text": item["word"], "score": float(item["score"])})
    return out
