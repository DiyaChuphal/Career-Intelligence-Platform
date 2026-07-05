# Career Intelligence Platform

An AI-assisted resume analysis and career insights web application built with Streamlit. Upload a resume (PDF or image) and get instant, structured feedback on your skills, resume completeness, and best-fit career paths — along with a downloadable PDF report.

## Features

- **Resume Parsing** — Extracts raw text from resumes in PDF, JPG, or PNG format (image uploads are processed using OCR via Tesseract).
- **Contact Extraction** — Automatically detects email addresses and phone numbers from resume text using regex pattern matching.
- **Skill Inventory** — Scans resume text against a curated list of 60+ technical and soft skills using word-boundary matching (avoids false positives like matching "c" inside "science").
- **Resume Completeness Score** — Scores a resume out of 100 based on presence of contact info, sufficient skill listings, experience/project sections, education details, and adequate length, with a full breakdown.
- **Recommended Career Paths** — Matches detected skills against 10 real career streams (Software Engineering, Frontend Development, Data Science & Analytics, AI/ML, DevOps & Cloud, Cybersecurity, UI/UX Design, Digital Marketing, Finance & Accounting, Human Resources) and ranks them by percentage match.
- **Skill Gap Analysis** — Highlights missing skills for your best-matched role and points to general learning resources (official docs, freeCodeCamp, Coursera, etc.) to close the gap.
- **PDF Report Export** — Generates a downloadable PDF summary of your score, skills, and role matches using ReportLab.

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend / App Framework | [Streamlit](https://streamlit.io/) |
| PDF Text Extraction | [pdfplumber](https://github.com/jsvine/pdfplumber) |
| Image OCR | [pytesseract](https://github.com/madmaze/pytesseract) + [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) |
| PDF Report Generation | [ReportLab](https://www.reportlab.com/) |
| Language | Python 3.10 |

## Project Structure

```
Career-Intelligence-Platform/
│
├── app.py                      # Router: sets page config and wires up navigation
├── requirements.txt
├── README.md
│
├── views/
│   └── home.py                 # Home page: hero, upload, parsing, extraction
│
├── pages/
│   └── 1_Career_Insights.py    # Career Insights page: score, skills, role matches, PDF export
│
├── utils/
│   ├── parser.py                # PDF/image text extraction + email/phone regex extraction
│   ├── analyzer.py               # Skill detection, role matching, completeness scoring
│   └── report_generator.py       # PDF report generation
│
├── assets/
├── data/
├── models/
├── notebooks/
└── uploads/
```

## Getting Started

### Prerequisites

- Python 3.10+
- [Tesseract OCR](https://github.com/UB-Mannheim/tesseract/wiki) installed separately (required only for image-based resume uploads)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/DiyaChuphal/Career-Intelligence-Platform.git
cd Career-Intelligence-Platform
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # macOS/Linux
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. (Windows only, for image OCR) Update the Tesseract path in `utils/parser.py` if your installation differs from the default:
```python
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
```

### Running the app

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`.

## How It Works

1. **Upload** — A resume (PDF, JPG, or PNG) is uploaded on the Home page.
2. **Extraction** — Text is pulled from the file (directly for PDFs, via OCR for images), and email/phone are extracted with regex.
3. **Analysis** — On the Career Insights page, the extracted text is scanned for known skills, scored for completeness, and matched against career-role skill requirements.
4. **Report** — Results can be exported as a PDF summary for offline reference or sharing.

## Limitations

- Skill and role matching is keyword-based, not a machine learning model — it reflects presence of known terms in the resume text rather than deep semantic understanding.
- OCR accuracy on image uploads depends on image quality; blurry or low-resolution photos may extract text with errors.
- The career-role and skill-resource mappings are curated manually and are not exhaustive.

## Author

Built by [Diya Chuphal](https://github.com/DiyaChuphal) as a portfolio project.
