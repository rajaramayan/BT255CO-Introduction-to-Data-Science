#!/usr/bin/env python3
"""
import_from_docx.py
===================
Import lecture notes from a Word (.docx) file into a unit notebook.

Examples
--------
Import a whole unit from a single Word file:
    python scripts/import_from_docx.py --unit 1 --file "Unit1_Notes.docx"

Import notes for one specific section:
    python scripts/import_from_docx.py --unit 1 --section "1.1" --file "Definition.docx"

Import lab notes:
    python scripts/import_from_docx.py --unit lab --section "Lab 3" --file "Lab3.docx"

How it works
------------
1. The script reads the Word document and converts it to Markdown.
2. It opens the target notebook (unit01.ipynb … unit09.ipynb or lab.ipynb).
3. It finds the cell whose heading matches --section (or replaces the
   placeholder in ALL section cells if --section is not given).
4. It writes the Markdown content into that cell and saves the notebook.
"""

import argparse
import os
import re
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ---------------------------------------------------------------------------
# Dependency checks
# ---------------------------------------------------------------------------
def _require(package, import_name=None):
    name = import_name or package
    try:
        return __import__(name)
    except ImportError:
        import subprocess
        print(f"Installing {package} …")
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        return __import__(name)

nbformat = _require("nbformat")
docx_mod = _require("python-docx", "docx")
Document = docx_mod.Document


# ---------------------------------------------------------------------------
# Word → Markdown conversion
# ---------------------------------------------------------------------------
def _inline(run):
    """Apply bold/italic formatting to a run."""
    text = run.text
    if not text:
        return ""
    if run.bold and run.italic:
        return f"***{text}***"
    if run.bold:
        return f"**{text}**"
    if run.italic:
        return f"*{text}*"
    return text


def docx_to_markdown(docx_path: str) -> str:
    """Convert a .docx file to a Markdown string."""
    doc = Document(docx_path)
    lines = []

    for para in doc.paragraphs:
        style = para.style.name
        text  = para.text.strip()

        if not text:
            lines.append("")
            continue

        if style.startswith("Heading 1"):
            lines.append(f"# {text}")
        elif style.startswith("Heading 2"):
            lines.append(f"## {text}")
        elif style.startswith("Heading 3"):
            lines.append(f"### {text}")
        elif style.startswith("Heading 4"):
            lines.append(f"#### {text}")
        elif "List Bullet" in style or "List Number" in style:
            prefix = "-" if "Bullet" in style else "1."
            lines.append(f"{prefix} {text}")
        else:
            # Preserve inline formatting
            lines.append("".join(_inline(r) for r in para.runs) or text)

    # Also extract text from tables
    for table in doc.tables:
        for row in table.rows:
            cells = [c.text.strip() for c in row.cells]
            lines.append("| " + " | ".join(cells) + " |")

    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Notebook helpers
# ---------------------------------------------------------------------------
def _notebook_path(unit: str) -> str:
    if unit.lower() == "lab":
        filename = "lab.ipynb"
    else:
        try:
            filename = f"unit{int(unit):02d}.ipynb"
        except ValueError:
            sys.exit(f"Error: --unit must be a number (1-9) or 'lab', got '{unit}'")
    path = os.path.join(BASE_DIR, filename)
    if not os.path.exists(path):
        sys.exit(
            f"Error: {filename} not found.\n"
            "Run  python scripts/generate_structure.py  first."
        )
    return path


def _section_heading(section: str) -> str:
    """Return the Markdown heading prefix used to identify a section cell."""
    return f"## {section}"


def _replace_in_cell(cell_source: str, new_md: str, section: str) -> str:
    """
    Preserve the section heading line(s) and the horizontal rule, then
    insert the new Markdown content below them.
    """
    lines = cell_source.split("\n")
    # Keep lines up to and including the heading
    header_lines = []
    for line in lines:
        header_lines.append(line)
        if line.startswith(f"## {section}"):
            break
    return "\n".join(header_lines) + "\n\n" + new_md.strip() + "\n"


# ---------------------------------------------------------------------------
# Main import logic
# ---------------------------------------------------------------------------
def import_notes(unit: str, section: str | None, docx_path: str):
    nb_path = _notebook_path(unit)
    md_content = docx_to_markdown(docx_path)

    with open(nb_path, "r", encoding="utf-8") as fh:
        nb = nbformat.read(fh, as_version=4)

    updated = 0

    if section:
        # Target a single section cell
        heading = _section_heading(section)
        for cell in nb.cells:
            if cell.cell_type == "markdown" and heading in cell.source:
                cell.source = _replace_in_cell(cell.source, md_content, section)
                updated += 1
                break
        if updated == 0:
            # Section not found – append as a new cell
            print(f"Warning: section '{section}' not found in notebook; appending as new cell.")
            nb.cells.append(nbformat.v4.new_markdown_cell(
                f"---\n\n## {section}\n\n{md_content}"
            ))
            updated = 1
    else:
        # No section specified: replace the FIRST placeholder cell
        # (the cell after the in-page TOC that still contains the template text)
        placeholder_re = re.compile(r"Replace this placeholder", re.IGNORECASE)
        for cell in nb.cells:
            if cell.cell_type == "markdown" and placeholder_re.search(cell.source):
                # Preserve header
                header_match = re.match(r"(---\s*\n\n## .+?\n)", cell.source)
                prefix = header_match.group(0) if header_match else ""
                cell.source = prefix + "\n" + md_content.strip() + "\n"
                updated += 1
                break

        if updated == 0:
            print("Warning: no placeholder cell found; appending content at the end.")
            nb.cells.append(nbformat.v4.new_markdown_cell(md_content))
            updated = 1

    with open(nb_path, "w", encoding="utf-8") as fh:
        nbformat.write(nb, fh)

    print(f"Imported '{os.path.basename(docx_path)}' → {os.path.basename(nb_path)}"
          + (f"  [section {section}]" if section else ""))


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def main():
    parser = argparse.ArgumentParser(
        description="Import lecture notes from a Word file into a unit notebook.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument("--unit",    required=True,
                        help="Unit number (1-9) or 'lab'")
    parser.add_argument("--section", default=None,
                        help="Section number, e.g. '1.1' or 'Lab 3'.  "
                             "Omit to replace the first placeholder cell.")
    parser.add_argument("--file",    required=True,
                        help="Path to the .docx file")
    args = parser.parse_args()

    if not os.path.exists(args.file):
        sys.exit(f"Error: file not found: {args.file}")
    if not args.file.lower().endswith(".docx"):
        sys.exit("Error: --file must be a .docx Word document.")

    import_notes(args.unit, args.section, args.file)


if __name__ == "__main__":
    main()
