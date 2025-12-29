# Code Quality Evaluation System

This application evaluates code quality using specialized AI agents with multi-language support.

## Setup

1. Install requirements:
```bash
pip install -r requirements_gemini.txt
```

2. Create `.env` file with your OpenAI API key:
```env
OPENAI_API_KEY=your-api-key-here
```

3. Get an OpenAI API key:
   - Go to [OpenAI Platform](https://platform.openai.com/api-keys)
   - Create an API key

## Usage

### Command Line Interface (CLI)
```bash
# Evaluate code from a file (English output by default)
python translation_cli.py -f path/to/code.py -l python

# Evaluate with Spanish translation
python translation_cli.py -f path/to/code.py -l python -o es

# Evaluate with Catalan translation
python translation_cli.py -f path/to/code.py -l python -o ca

# Evaluate with Galician translation
python translation_cli.py -f path/to/code.py -l python -o gl

# Evaluate with Basque translation
python translation_cli.py -f path/to/code.py -l python -o eu

# Evaluate inline code snippet
python translation_cli.py -c "def example(): return True" -l python

# Verbose output with detailed report
python translation_cli.py -f path/to/code.js -l javascript -v
```

Options:
- `-c/--code`: Direct code snippet
- `-f/--file`: Path to code file
- `-l/--language`: Programming language (required)
- `-o/--output-lang`: Output language (ISO code, default: en)
- `-v/--verbose`: Show detailed report
- `-b/--background`: Run in background

### Supported Output Languages

**Spanish State Languages (ISO-639):**
- `es` - Spanish (Español)
- `ca` - Catalan (Català)
- `gl` - Galician (Galego)
- `eu` - Basque (Euskara)

**Other Languages:**
- `en` - English (default)
- `fr` - French
- `de` - German
- `it` - Italian
- `pt` - Portuguese

## Agents

- **Code Quality**: Checks best practices and maintainability
- **Security**: Identifies vulnerabilities
- **Performance**: Finds optimization opportunities
- **Documentation**: Evaluates code comments and explanations
- **Manager**: Compiles final report and score
