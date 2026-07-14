# BT 255CO — Introduction to Data Science

> **Live book:** https://rajaramayan.github.io/BT255CO-Introduction-to-Data-Science/

A [Jupyter Book](https://jupyterbook.org) containing lecture notes for **BT 255CO Introduction to Data Science**.  
The left sidebar is the clickable Table of Contents; each unit opens as a full page of notes.

---

## Project Structure

```
.
├── intro.md                  ← Home page / full syllabus (TOC)
├── unit01.ipynb              ← Unit 1 lecture notes
├── unit02.ipynb              ← Unit 2 lecture notes
│   …
├── unit09.ipynb              ← Unit 9 lecture notes
├── lab.ipynb                 ← Laboratory Work notes
│
├── _config.yml               ← Jupyter Book settings
├── _toc.yml                  ← Table of Contents definition
├── requirements.txt          ← Python dependencies
│
├── scripts/
│   ├── generate_structure.py ← Creates notebook skeletons (run once)
│   └── import_from_docx.py  ← Imports Word docs into notebooks
│
└── .github/workflows/
    └── deploy.yml            ← Auto-deploys to GitHub Pages on every push
```

---

## Adding / Updating Lecture Notes

### Option A — Edit notebooks directly in VS Code / Jupyter Lab

Open any `unitXX.ipynb` file and edit the Markdown cells.  
Each section (1.1, 1.2 …) is a separate cell — replace the placeholder text with your notes.

### Option B — Import from a Word (.docx) file

**One section at a time:**
```bash
python scripts/import_from_docx.py --unit 1 --section "1.1" --file "Unit1_Definition.docx"
python scripts/import_from_docx.py --unit 2 --section "2.3" --file "Cleaning.docx"
python scripts/import_from_docx.py --unit lab --section "Lab 3" --file "Lab3_notes.docx"
```

**Entire unit from one file:**
```bash
python scripts/import_from_docx.py --unit 6 --file "Unit6_MachineLearning.docx"
```

> The script converts headings, bold, italic, bullet lists, and tables from the Word doc to Markdown automatically.

---

## Building the Book Locally

```bash
pip install -r requirements.txt
jupyter-book build .
# Open _build/html/index.html in your browser
```

---

## Publishing to GitHub Pages (one-time setup)

1. Push this folder to the `main` branch of  
   `https://github.com/rajaramayan/BT255CO-Introduction-to-Data-Science`

2. In the repository **Settings → Pages**:
   - **Source:** `GitHub Actions`

3. Every subsequent `git push` to `main` will automatically rebuild and redeploy the book.

---

## Quick Start (first push)

```bash
cd "BT255CO Introduction to Data Science"
git init
git remote add origin https://github.com/rajaramayan/BT255CO-Introduction-to-Data-Science.git
git add .
git commit -m "Initial commit: Jupyter Book structure"
git branch -M main
git push -u origin main
```

---

## Re-generating notebook skeletons

If you need fresh skeleton notebooks (warning: overwrites existing content):

```bash
python scripts/generate_structure.py --force
```
