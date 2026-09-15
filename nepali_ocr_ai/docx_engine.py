"""
OpenXML Word (.docx) Repair and Font Normalization Engine.
Implements INV-NEP-002.
"""

from typing import Dict, Any
import os

try:
    import docx
    from docx.oxml.ns import qn
except ImportError:
    docx = None

from .transcoder import unicode_to_preeti, preeti_to_unicode


def repair_word_document(
    input_docx_path: str,
    output_docx_path: str,
    target_font_mode: str = "unicode_kalimati"
) -> Dict[str, Any]:
    """
    Parses OpenXML Word document, isolates paragraph and table text runs,
    transcodes between legacy Preeti and Unicode while strictly preserving styles and layouts.
    """
    if not os.path.exists(input_docx_path):
        raise FileNotFoundError(f"Input file not found: {input_docx_path}")
        
    if docx is None:
        return {
            "error": "python-docx is not installed.",
            "output_docx_path": "",
            "runs_modified": 0,
            "tables_preserved": 0
        }
        
    doc = docx.Document(input_docx_path)
    runs_modified = 0
    tables_count = len(doc.tables)
    
    # Process all paragraphs
    for p in doc.paragraphs:
        for r in p.runs:
            if not r.text or not r.text.strip():
                continue
            if target_font_mode == "unicode_kalimati":
                # Convert Preeti to Unicode and update font tag
                converted = preeti_to_unicode(r.text)
                if converted != r.text:
                    r.text = converted
                    r.font.name = "Kalimati"
                    runs_modified += 1
            elif target_font_mode == "legacy_preeti":
                # Convert Unicode to Preeti and update font tag
                converted = unicode_to_preeti(r.text)
                if converted != r.text:
                    r.text = converted
                    r.font.name = "Preeti"
                    runs_modified += 1
                    
    # Process all tables
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    for r in p.runs:
                        if not r.text or not r.text.strip():
                            continue
                        if target_font_mode == "unicode_kalimati":
                            converted = preeti_to_unicode(r.text)
                            if converted != r.text:
                                r.text = converted
                                r.font.name = "Kalimati"
                                runs_modified += 1
                        elif target_font_mode == "legacy_preeti":
                            converted = unicode_to_preeti(r.text)
                            if converted != r.text:
                                r.text = converted
                                r.font.name = "Preeti"
                                runs_modified += 1
                                
    doc.save(output_docx_path)
    return {
        "output_docx_path": output_docx_path,
        "runs_modified": runs_modified,
        "tables_preserved": tables_count,
        "target_font_mode": target_font_mode
    }
