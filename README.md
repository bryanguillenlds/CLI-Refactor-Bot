# Clean Code Bot

A CLI tool that takes messy, undocumented code files and returns refactored versions following **SOLID principles** with comprehensive documentation — powered by AI (Groq + Llama 3.3).

## How It Works

1. You give it a code file (Python, JavaScript, TypeScript, Java, etc.)
2. The tool validates the input and checks for security issues (prompt injection)
3. It sends the code to an LLM using **Chain of Thought** prompting — the AI first analyzes the code step-by-step, then produces the refactored version
4. You get back clean, documented code

## Installation

```bash
# Clone the repository
git clone https://github.com/your-username/assuresoft_CC_bot.git
cd assuresoft_CC_bot

# Install dependencies
pip install -r requirements.txt
```

## Configuration

1. Sign up for a free API key at [groq.com](https://console.groq.com)
2. Copy the example environment file and add your key:

```bash
cp .env.example .env
```

3. Edit `.env` and replace `your-api-key-here` with your actual Groq API key

## Usage

```bash
# Basic usage — prints refactored code to terminal
python -m clean_code_bot examples/dirty_python.py

# Save the output to a file
python -m clean_code_bot examples/dirty_python.py -o cleaned.py

# See the AI's step-by-step analysis too
python -m clean_code_bot examples/dirty_python.py --show-analysis

# Use a different model
python -m clean_code_bot examples/dirty_python.py -m llama-3.1-8b-instant
```

### Options

| Option | Short | Description |
|--------|-------|-------------|
| `--output PATH` | `-o` | Write clean code to a file (default: print to terminal) |
| `--show-analysis` | `-a` | Show the AI's reasoning before the refactored code |
| `--model NAME` | `-m` | Override the Groq model (default: `llama-3.3-70b-versatile`) |
| `--help` | | Show help message |

### Supported Languages

Python, JavaScript, TypeScript, JSX, TSX, Java, C#, Ruby, Go, Rust, C, C++, PHP, Swift, Kotlin.

## Examples

The `examples/` folder contains before-and-after samples:

| Before | After |
|--------|-------|
| `dirty_python.py` — Single-letter variables, magic numbers, no docs | `clean_python.py` — Descriptive names, constants, docstrings |
| `dirty_javascript.js` — Callbacks, `var`, poor naming | `clean_javascript.js` — async/await, JSDoc, modern patterns |

## Security

The tool includes protection against **prompt injection** attacks (malicious instructions hidden in code comments):

- **Input validation**: Rejects non-code files, oversized files, and empty files
- **Pattern detection**: Scans for known injection phrases and flags them
- **Prompt anchoring**: The system prompt explicitly instructs the AI to ignore embedded directives

## Project Structure

```
assuresoft_CC_bot/
├── clean_code_bot/
│   ├── cli.py          # CLI entry point (Click)
│   ├── analyzer.py     # Groq API integration
│   ├── prompts.py      # Chain of Thought prompt templates
│   └── sanitizer.py    # Input validation & security
├── examples/           # Before/after code samples
├── requirements.txt    # Python dependencies
└── README.md
```
