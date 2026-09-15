"""
nepali-ocr-ai CLI entrypoint.
"""

import typer
from rich.console import Console
from .transcoder import unicode_to_preeti, preeti_to_unicode
from .grammar import check_nepali_grammar
from .docx_engine import repair_word_document

app = typer.Typer(help="🇳🇵 Nepali OCR, Grammar & Word Automation Engine")
console = Console()


@app.command()
def convert(
    text: str = typer.Argument(..., help="Text to convert"),
    source: str = typer.Option("unicode", "--from", "-f", help="Source encoding (unicode / preeti)"),
    target: str = typer.Option("preeti", "--to", "-t", help="Target encoding (unicode / preeti)")
):
    """Convert text between Unicode Devanagari and Preeti font codes."""
    if source.lower() == "unicode" and target.lower() == "preeti":
        res = unicode_to_preeti(text)
    elif source.lower() == "preeti" and target.lower() == "unicode":
        res = preeti_to_unicode(text)
    else:
        res = text
        
    console.print(f"[bold green]Converted Result:[/bold green] {res}")


@app.command()
def lint(
    text: str = typer.Argument(..., help="Nepali text to lint for Varnavinyas & grammar")
):
    """Check Nepali text for grammar, spelling, and Varnavinyas orthography errors."""
    report = check_nepali_grammar(text)
    console.print(f"[bold cyan]Corrected Text:[/bold cyan] {report['corrected_text']}")
    console.print(f"[bold yellow]Issues Found ({report['issue_count']}):[/bold yellow]")
    for issue in report["issues_found"]:
        console.print(f"  • [red]{issue['original']}[/red] ➔ [green]{issue['replacement']}[/green] ({issue['category']}): {issue['explanation']}")


@app.command()
def repair_docx(
    input_file: str = typer.Argument(..., help="Path to input .docx file"),
    output_file: str = typer.Option(..., "--output", "-o", help="Path to output .docx file"),
    font: str = typer.Option("unicode_kalimati", "--font", help="Target font mode (unicode_kalimati / legacy_preeti)")
):
    """Repair broken font runs in a Word document while preserving tables and formatting."""
    res = repair_word_document(input_file, output_file, font)
    console.print(f"[bold green]Word Document Repaired Successfully![/bold green]")
    console.print(f"  • Modified Runs: {res['runs_modified']}")
    console.print(f"  • Tables Preserved: {res['tables_preserved']}")
    console.print(f"  • Output Path: {res['output_docx_path']}")


if __name__ == "__main__":
    app()
