"""CLI entry point for the Clean Code Bot."""

import os

import click
from dotenv import load_dotenv

from clean_code_bot.analyzer import analyze_and_refactor, DEFAULT_MODEL
from clean_code_bot.sanitizer import validate_and_sanitize

load_dotenv()


@click.command()
@click.argument("input_file", type=click.Path(exists=True, readable=True))
@click.option(
    "--output", "-o",
    type=click.Path(),
    default=None,
    help="Output file path. Defaults to stdout.",
)
@click.option(
    "--show-analysis", "-a",
    is_flag=True,
    default=False,
    help="Show the AI's step-by-step analysis before the code.",
)
@click.option(
    "--model", "-m",
    default=DEFAULT_MODEL,
    help=f"Groq model to use (default: {DEFAULT_MODEL}).",
)
def main(input_file, output, show_analysis, model):
    """Clean Code Bot: Refactor and document your code using AI.

    Accepts a code file and returns an optimized version following SOLID
    principles with comprehensive documentation.
    """
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise click.ClickException(
            "GROQ_API_KEY not found. "
            "Set it in a .env file or as an environment variable."
        )

    with open(input_file, "r") as f:
        raw_code = f.read()

    file_ext = os.path.splitext(input_file)[1]

    try:
        sanitized_code = validate_and_sanitize(raw_code, file_ext)
    except ValueError as e:
        raise click.ClickException(str(e))

    click.echo("Analyzing and refactoring your code... This may take a moment.\n")

    try:
        result = analyze_and_refactor(sanitized_code, file_ext, api_key, model)
    except RuntimeError as e:
        raise click.ClickException(str(e))

    if show_analysis:
        click.echo("--- Analysis ---\n")
        click.echo(result["analysis"])
        click.echo("\n--- Refactored Code ---\n")

    if output:
        with open(output, "w") as f:
            f.write(result["refactored_code"])
        click.echo(f"Clean code written to {output}")
    else:
        click.echo(result["refactored_code"])
