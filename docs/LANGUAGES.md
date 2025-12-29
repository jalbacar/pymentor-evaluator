# Supported Languages / Idiomas Soportados

This document lists all supported output languages for the Code Quality Evaluation System using ISO-639 language codes.

## Spanish State Languages / Lenguas del Estado Español

The system provides full support for all co-official languages of Spain using ISO-639 standard codes:

### Español (Spanish)
- **Code**: `es` (ISO-639)
- **Example**: `python translation_cli.py -f code.py -l python -o es`

### Català (Catalan)
- **Code**: `ca` (ISO-639)
- **Example**: `python translation_cli.py -f code.py -l python -o ca`
- **Note**: Catalan is spoken in Catalonia, Valencia (as Valencian), and the Balearic Islands

### Galego (Galician)
- **Code**: `gl` (ISO-639)
- **Example**: `python translation_cli.py -f code.py -l python -o gl`
- **Note**: Galician is spoken in Galicia

### Euskara (Basque)
- **Code**: `eu` (ISO-639)
- **Example**: `python translation_cli.py -f code.py -l python -o eu`
- **Note**: Basque is spoken in the Basque Country and parts of Navarre

## Other Supported Languages / Otros Idiomas Soportados

### English
- **Code**: `en` (default)
- **Example**: `python translation_cli.py -f code.py -l python`

### Français (French)
- **Code**: `fr`
- **Example**: `python translation_cli.py -f code.py -l python -o fr`

### Deutsch (German)
- **Code**: `de`
- **Example**: `python translation_cli.py -f code.py -l python -o de`

### Italiano (Italian)
- **Code**: `it`
- **Example**: `python translation_cli.py -f code.py -l python -o it`

### Português (Portuguese)
- **Code**: `pt`
- **Example**: `python translation_cli.py -f code.py -l python -o pt`

## How Translation Works

The system uses an AI-powered translation agent that:
1. Receives the evaluation results in English
2. Translates all text fields while preserving:
   - Technical terminology accuracy
   - JSON structure
   - Numerical scores
   - Code examples
3. Adapts the translation to the target language's technical context

## Adding New Languages

To request support for additional languages, the system can handle any language supported by the underlying LLM (GPT-3.5 Turbo). Simply use the appropriate ISO language code with the `-o` flag.

Common ISO codes:
- `pt-br` - Brazilian Portuguese
- `zh` - Chinese
- `ja` - Japanese
- `ko` - Korean
- `ru` - Russian
- `ar` - Arabic
- `hi` - Hindi

Example:
```bash
python translation_cli.py -f code.py -l python -o pt-br
```
