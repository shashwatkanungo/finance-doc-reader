# 📄 Term Sheet Entity Extraction API

A **FastAPI-based** service that extracts **structured information** from investment term sheets and similar legal/financial documents (PDF or text).

This API uses a hybrid approach combining **rule-based regex extraction** and **Transformer-based Named Entity Recognition (NER)** for **high accuracy**.

---

## 🚀 Features

- **Upload PDF or Text** and get back:
  - Company names, investors, organizations
  - Key people
  - Monetary amounts with currency
  - Dates (absolute & relative)
  - Rates & percentages
  - Tenors (time periods like `5 years`, `60 months`)

- **Hybrid extraction**:
  - **Rule-based** for exact patterns
  - **Model-based** using `dslim/bert-base-NER`

- **Currency detection**
- **Clean output** with no subword tokens or irrelevant numbers
- **Works offline** after initial model download

---

## 📂 Project Structure

```
TFO/
├── app/
│   ├── main.py          # FastAPI entry point
│   ├── api.py           # API routes
│   ├── processor.py     # Rule-based + model-based extraction logic
│   ├── ner_model.py     # HuggingFace transformers NER pipeline
│   └── utils.py         # PDF text extraction & helpers
├── requirements.txt
└── README.md
```

---

## 🛠 Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/term-sheet-extractor.git
cd term-sheet-extractor
```

### 2. Create virtual environment

```bash
python3 -m venv venv
source venv/bin/activate   # macOS/Linux
# venv\Scripts\activate    # Windows
```

### 3. Install dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

> 💡 **Note:** For macOS M1/M2 users, PyTorch will auto-detect ARM64 wheels.

---

## 📜 Requirements

**requirements.txt:**
```txt
fastapi
uvicorn
transformers
torch
torchvision
pytesseract
pdfplumber
python-multipart
```

---

## ▶️ Running the API

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

You'll see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
```

Open your browser at:
```
http://127.0.0.1:8000/docs
```
to access the **Swagger UI** for testing.

---

## 📤 Example API Call

### Request (via Swagger or curl):

```bash
curl -X POST "http://127.0.0.1:8000/uploadfile/" \
     -F "file=@BankABC_TermSheet_Template.pdf"
```

### Response:

```json
{
  "status": "ok",
  "file": "BankABC_TermSheet_Template.pdf",
  "result": {
    "document": "BankABC_TermSheet_Template.pdf",
    "snippet": "SUMMARY OF TERMS FOR A PROPOSED INVESTMENT...",
    "entities": {
      "rule_based": {
        "ISIN": [],
        "DATES": ["2014", "within 60 days", "within 30 days"],
        "AMOUNTS": ["5000000", "400000", "10000"],
        "TENORS": ["5 years", "60 months", "12 months"],
        "RATES": ["25%", "10%", "1%"],
        "CURRENCY": ["INR"]
      },
      "model_based": {
        "organization": [
          "Surya Power Magic Private Limited",
          "Infuse Capital",
          "CIIE Initiatives",
          "XX Technologies Private Limited"
        ],
        "person": [],
        "date": ["2014"],
        "money": ["INR 5,000,000"]
      }
    }
  }
}
```

---

## 🧠 How It Works

1. **PDF to Text** – Extracts text using `pdfplumber`
2. **Rule-Based Extraction** – Regex patterns for currency, amounts, rates, tenors, dates, ISINs
3. **Model-Based Extraction** – HuggingFace NER model `dslim/bert-base-NER`
4. **Merge & Clean** – Deduplicate and normalize results for clean JSON output

---

## 🔧 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/uploadfile/` | Upload PDF/text file for entity extraction |
| `GET` | `/docs` | Interactive API documentation (Swagger UI) |
| `GET` | `/` | API health check |

---

## 📌 Notes

- Large PDFs may take longer due to model inference time
- The first run will download the NER model from HuggingFace
- Works best with structured financial/legal documents
- Supports both PDF and plain text file uploads

---


## 🧪 Testing

Run the API and test with sample documents:

```bash
# Test with curl
curl -X POST "http://127.0.0.1:8000/uploadfile/" \
     -F "file=@sample_termsheet.pdf"

# Or use the Swagger UI at http://127.0.0.1:8000/docs
```

---


## 👨‍💻 Author

**Shashwat Kanungo**
- 📧 Email: your.email@example.com
- 🔗 GitHub: [@your-username](https://github.com/your-username)
- 💼 LinkedIn: [Your LinkedIn Profile](https://linkedin.com/in/your-profile)
