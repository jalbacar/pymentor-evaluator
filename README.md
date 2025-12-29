# 🐍 Python Code Quality Evaluator

AI-powered code quality evaluation using CrewAI agents with multi-language support and certification level awareness.

## ✨ Features

- 🤖 Multi-agent code review system powered by AI
- 🔒 Security vulnerability detection
- ⚡ Performance optimization suggestions
- 📚 Documentation quality analysis
- 🌍 Multi-language translation support (5 languages)
- 🎓 Certification level-aware evaluation (PCEP, PCAP, PCPP)
- 🌐 Web interface with Streamlit
- 💻 Command-line interface
- 🔑 Multi-provider AI support (OpenAI, OpenRouter)

## 📁 Project Structure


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
