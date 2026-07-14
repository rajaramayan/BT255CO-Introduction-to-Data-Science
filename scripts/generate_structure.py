#!/usr/bin/env python3
"""
generate_structure.py
=====================
Run this script ONCE to create all unit notebook skeletons.

Usage:
    python scripts/generate_structure.py

The script creates unit01.ipynb … unit09.ipynb and lab.ipynb in the
project root, each pre-populated with section headings from the syllabus.
Existing notebooks are NOT overwritten (use --force to overwrite).
"""

import argparse
import os
import sys

# ---------------------------------------------------------------------------
# Ensure nbformat is available
# ---------------------------------------------------------------------------
try:
    import nbformat
except ImportError:
    print("nbformat not found – installing …")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "nbformat"])
    import nbformat

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ---------------------------------------------------------------------------
# Syllabus data
# ---------------------------------------------------------------------------
UNITS = [
    {
        "num": 1, "filename": "unit01", "hours": 4, "has_code": False,
        "title": "Unit 1: Introduction to Data Science",
        "sections": [
            ("1.1", "Definition and Scope"),
            ("1.2", "Applications of Data Science"),
            ("1.3", "Limitations of Data Science"),
            ("1.4", "Types of Data"),
            ("1.5", "Data Science Life-Cycle"),
            ("1.6", "Collection, Cleaning, and Preprocessing"),
            ("1.7", "Storage and Retrieval"),
            ("1.8", "Common Methodologies (CRISP-DM, OSEMN)"),
        ],
    },
    {
        "num": 2, "filename": "unit02", "hours": 5, "has_code": True,
        "title": "Unit 2: Data Munging",
        "sections": [
            ("2.1", "Data Quality"),
            ("2.2", "Common Issues with Real-World Data"),
            ("2.3", "Ways to Clean and Standardize Data"),
            ("2.4", "Data Enrichment"),
            ("2.5", "Data Validation"),
        ],
    },
    {
        "num": 3, "filename": "unit03", "hours": 3, "has_code": True,
        "title": "Unit 3: Statistical Analysis in Python",
        "sections": [
            ("3.1", "Hypothesis Testing"),
            ("3.2", "Correlation and Regression Analysis"),
        ],
    },
    {
        "num": 4, "filename": "unit04", "hours": 4, "has_code": True,
        "title": "Unit 4: Descriptive Statistics",
        "sections": [
            ("4.1", "Measures of Central Tendency and Dispersion"),
            ("4.2", "Data Visualization with Matplotlib and Seaborn"),
        ],
    },
    {
        "num": 5, "filename": "unit05", "hours": 4, "has_code": True,
        "title": "Unit 5: Data Visualization",
        "sections": [
            ("5.1", "Exploring Data through Graphs and Charts"),
            ("5.2", "Interactive Visualization Tools (Plotly, Google Chart, Leaflet)"),
        ],
    },
    {
        "num": 6, "filename": "unit06", "hours": 10, "has_code": True,
        "title": "Unit 6: Machine Learning",
        "sections": [
            ("6.1", "Types of Machine Learning"),
            ("6.2", "Supervised vs. Unsupervised Learning"),
            ("6.2.1", "Linear Regression"),
            ("6.2.2", "Decision Trees and Random Forests"),
            ("6.2.3", "Support Vector Machines"),
            ("6.3.1", "Clustering (K-means, Hierarchical)"),
            ("6.3.2", "Dimensionality Reduction (PCA)"),
        ],
    },
    {
        "num": 7, "filename": "unit07", "hours": 5, "has_code": False,
        "title": "Unit 7: Introduction to Big Data",
        "sections": [
            ("7.1", "Introduction to Big Data"),
            ("7.2", "The History of Big Data"),
            ("7.3", "The Six Vs of Big Data"),
            ("7.4", "Characteristics of Big Data"),
            ("7.5", "Challenges and Future of Big Data"),
            ("7.6", "Practices and Use Cases of Big Data"),
            ("7.7", "Data Warehouse and Data Lakes"),
            ("7.8", "Big Data Analytics"),
        ],
    },
    {
        "num": 8, "filename": "unit08", "hours": 6, "has_code": False,
        "title": "Unit 8: Data Science Ethics and Privacy",
        "sections": [
            ("8.1", "Data Science Ethics"),
            ("8.2", "Principles of Data Ethics"),
            ("8.3", "Privacy Concerns and Regulations"),
            ("8.4", "Benefits of Data Ethics"),
            ("8.5", "Laws Related to the Protection of Data, Algorithms, and AI"),
            ("8.6", "Considerations for Ethics and Data Science"),
        ],
    },
    {
        "num": 9, "filename": "unit09", "hours": 2, "has_code": True,
        "title": "Unit 9: Case Study",
        "sections": [
            ("9.1", "Real Life Usage of Data Science Systems"),
            ("9.2", "Case Study: Amazon Recommendation System"),
        ],
    },
]

LAB_SECTIONS = [
    ("Lab 1",  "Review of Python Programming"),
    ("Lab 2",  "Key Python Libraries (TensorFlow, SciPy, NumPy, Pandas, Matplotlib)"),
    ("Lab 3",  "Data Collection and Preprocessing"),
    ("Lab 4",  "Data Visualization with Matplotlib and Seaborn"),
    ("Lab 5",  "Interactive Visualization Tools (Plotly, Google Chart, Leaflet)"),
    ("Lab 6",  "Implementing Machine Learning Algorithms"),
    ("Lab 7",  "Unsupervised Learning Techniques"),
    ("Lab 8",  "Introduction to Big Data Tools (Hadoop, Spark, PowerBI, Tableau)"),
    ("Lab 9",  "Real-Time Analytics with Apache Kafka"),
    ("Lab 10", "Case Study Analysis"),
]

NB_METADATA = {
    "kernelspec": {
        "display_name": "Python 3",
        "language": "python",
        "name": "python3",
    },
    "language_info": {
        "codemirror_mode": {"name": "ipython", "version": 3},
        "file_extension": ".py",
        "mimetype": "text/x-python",
        "name": "python",
        "pygments_lexer": "ipython3",
        "version": "3.8.0",
    },
}


# ---------------------------------------------------------------------------
# Notebook builder
# ---------------------------------------------------------------------------
def build_notebook(title, hours, sections, has_code=False):
    nb = nbformat.v4.new_notebook(metadata=NB_METADATA)
    cells = []

    # Title / header
    cells.append(nbformat.v4.new_markdown_cell(
        f"# {title}\n\n"
        f"**Course:** BT 255CO — Introduction to Data Science &nbsp;|&nbsp; "
        f"**Duration:** {hours} Hours\n\n---"
    ))

    # In-page table of contents
    toc_lines = ["## Topics Covered\n"]
    for num, name in sections:
        anchor = (num + "-" + name).lower()
        for ch in " ,()/":
            anchor = anchor.replace(ch, "-")
        anchor = anchor.replace(".", "-").strip("-")
        toc_lines.append(f"- [{num} {name}](#{anchor})")
    cells.append(nbformat.v4.new_markdown_cell("\n".join(toc_lines)))

    # One cell per section
    for num, name in sections:
        header = f"---\n\n## {num} {name}\n"
        placeholder = (
            "\n> **Lecture Notes**\n>\n"
            "> *Replace this placeholder with your notes.*  \n"
            "> *To import from a Word document run:*\n>\n"
            f"> ```\n"
            f"> python scripts/import_from_docx.py "
            f"--unit {title.split(':')[0].strip()} "
            f'--section "{num}" '
            f"--file path/to/notes.docx\n"
            f"> ```\n"
        )
        cells.append(nbformat.v4.new_markdown_cell(header + placeholder))

        if has_code:
            cells.append(nbformat.v4.new_code_cell(
                f"# ── {num} {name} ──\n# Add Python code / examples here\n"
            ))

    # Summary & review questions
    cells.append(nbformat.v4.new_markdown_cell(
        "---\n\n## Summary\n\n> *Add a summary of this unit here.*\n\n"
        "## Review Questions\n\n"
        "1. *(Add question 1)*\n"
        "2. *(Add question 2)*\n"
        "3. *(Add question 3)*\n"
    ))

    nb.cells = cells
    return nb


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
def main():
    parser = argparse.ArgumentParser(description="Generate unit notebook skeletons.")
    parser.add_argument("--force", action="store_true",
                        help="Overwrite notebooks that already exist.")
    args = parser.parse_args()

    created, skipped = 0, 0

    all_items = UNITS + [{
        "filename": "lab", "hours": 30, "has_code": True,
        "title": "Laboratory Work",
        "sections": LAB_SECTIONS,
    }]

    for item in all_items:
        path = os.path.join(BASE_DIR, f"{item['filename']}.ipynb")
        if os.path.exists(path) and not args.force:
            print(f"  [skip]    {item['filename']}.ipynb  (already exists; use --force to overwrite)")
            skipped += 1
            continue

        nb = build_notebook(item["title"], item["hours"], item["sections"], item.get("has_code", False))
        with open(path, "w", encoding="utf-8") as fh:
            nbformat.write(nb, fh)
        print(f"  [created] {item['filename']}.ipynb  — {item['title']}")
        created += 1

    print(f"\n  Done.  {created} created, {skipped} skipped.")


if __name__ == "__main__":
    main()
