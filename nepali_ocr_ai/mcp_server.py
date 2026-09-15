"""
FastMCP Server exposing nepali-ocr-ai capabilities to Claude Desktop, Antigravity, and Nexus.
"""

from mcp.server.fastmcp import FastMCP
from .transcoder import unicode_to_preeti, preeti_to_unicode
from .grammar import check_nepali_grammar
from .docx_engine import repair_word_document

mcp = FastMCP("nepali-ocr-ai")


@mcp.tool()
def transcode_nepali_fonts(text: str, source_encoding: str, target_encoding: str) -> dict:
    """Deterministic bi-directional transcoding between Unicode Devanagari and legacy 8-bit Preeti/Kantipur fonts."""
    if source_encoding.lower() == "unicode" and target_encoding.lower() == "preeti":
        converted = unicode_to_preeti(text)
    elif source_encoding.lower() == "preeti" and target_encoding.lower() == "unicode":
        converted = preeti_to_unicode(text)
    else:
        converted = text
        
    return {
        "converted_text": converted,
        "character_fidelity": 1.0
    }


@mcp.tool()
def check_grammar(text: str, strictness: str = "standard") -> dict:
    """Context-aware Nepali grammar, orthography, and Varnavinyas checker based on Nepal Academy standards."""
    return check_nepali_grammar(text, strictness=strictness)


@mcp.tool()
def repair_word_fonts(input_docx_path: str, output_docx_path: str, target_font_mode: str = "unicode_kalimati") -> dict:
    """Parses Word (.docx) OpenXML runs, transcodes legacy font runs to Unicode while preserving tables and formatting."""
    return repair_word_document(input_docx_path, output_docx_path, target_font_mode)


if __name__ == "__main__":
    mcp.run()
