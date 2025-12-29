# Python Institute Certification Levels

This document explains how the code evaluation system adapts to different Python Institute certification levels.

## Overview

The system automatically adjusts which AI agents are active based on the student's certification level, ensuring that feedback is appropriate and not overwhelming for beginners.

## Certification Levels

### 🟢 PCEP - Python Certified Entry-Level Programmer

**Target Audience**: Beginners learning Python fundamentals

**Active Agents**:
- ✅ Code Quality Agent (basic checks only)
- ✅ Documentation Agent (basic documentation)
- ❌ Security Agent (disabled - too advanced)
- ❌ Performance Agent (disabled - too advanced)
- ❌ Recommendations Agent (disabled - too advanced)

**Focus Areas**:
- Basic syntax correctness
- Variable naming conventions
- Simple function structure
- Basic control flow (if, loops)
- Code formatting (PEP 8 basics)
- Simple comments

**Skipped Checks**:
- Advanced OOP concepts
- Design patterns
- Performance optimization
- Security vulnerabilities
- Type hints
- Decorators
- Context managers
- Advanced exception handling

**Example Usage**:
```bash
python translation_cli.py -f student_code.py -l python --level PCEP
```

---

### 🟡 PCAP - Python Certified Associate Programmer (Default)

**Target Audience**: Intermediate Python developers

**Active Agents**:
- ✅ Code Quality Agent (full analysis)
- ✅ Security Agent (basic security checks)
- ✅ Documentation Agent (comprehensive)
- ❌ Performance Agent (disabled)
- ❌ Recommendations Agent (disabled)

**Focus Areas**:
- Object-Oriented Programming principles
- Exception handling patterns
- Modules and packages structure
- File operations
- Type hints (basic usage)
- Code organization
- Full PEP 8 compliance
- Proper documentation

**Skipped Checks**:
- Advanced design patterns
- Performance profiling
- Metaprogramming
- Advanced security (SQL injection, XSS, etc.)
- Concurrency issues
- Memory optimization

**Example Usage**:
```bash
python translation_cli.py -f student_code.py -l python --level PCAP
# or simply (PCAP is default):
python translation_cli.py -f student_code.py -l python
```

---

### 🔴 PCPP - Python Certified Professional Programmer

**Target Audience**: Advanced Python professionals

**Active Agents**:
- ✅ Code Quality Agent (full analysis)
- ✅ Security Agent (comprehensive security)
- ✅ Performance Agent (optimization analysis)
- ✅ Documentation Agent (professional standards)
- ✅ Recommendations Agent (advanced examples)

**Focus Areas**:
- Design patterns implementation
- Advanced OOP (metaclasses, descriptors)
- Performance optimization
- Security best practices
- Testing strategies
- Concurrency and parallelism
- Memory management
- Advanced type hints
- Functional programming patterns
- Metaprogramming

**Skipped Checks**: None (all checks active)

**Example Usage**:
```bash
python translation_cli.py -f professional_code.py -l python --level PCPP
```

---

## Command Line Options

### Basic Usage
```bash
python translation_cli.py -f <file> -l <language> --level <LEVEL>
```

### Parameters
- `-f, --file`: Path to code file to evaluate
- `-l, --language`: Programming language (required)
- `--level`: Certification level (PCEP, PCAP, PCPP). Default: PCAP
- `-o, --output-lang`: Output language (en, es, ca, gl, eu)
- `-v, --verbose`: Enable verbose output
- `-b, --background`: Run in background

### Examples

**Entry-Level Student (PCEP)**:
```bash
python translation_cli.py -f beginner_code.py -l python --level PCEP -o es
```

**Associate Level (PCAP)**:
```bash
python translation_cli.py -f intermediate_code.py -l python --level PCAP -o ca
```

**Professional Level (PCPP)**:
```bash
python translation_cli.py -f advanced_code.py -l python --level PCPP -o en
```

---

## Output Differences by Level

### PCEP Output
- Simple, beginner-friendly recommendations
- Focus on syntax and basic best practices
- No overwhelming technical details
- 2-3 agents active (faster evaluation)

### PCAP Output
- Intermediate recommendations
- OOP and security considerations
- Balanced technical depth
- 3-4 agents active

### PCPP Output
- Professional-grade analysis
- All aspects covered (quality, security, performance)
- Advanced code examples
- Design pattern suggestions
- 5-6 agents active (comprehensive evaluation)

---

## Generated Files

Each evaluation generates a `recomendaciones_YYYYMMDD_HHMMSS.py` file containing:

1. **Certification Level Information**
   - Active agents for the level
   - Focus areas
   
2. **Evaluation Results**
   - Score (0-100)
   - Summary
   - Recommendations (ordered by priority)
   - Critical issues

3. **Code Examples** (PCPP only)
   - Bad vs Good code comparisons
   - Specific to your code

4. **Original Code**
   - Your evaluated code for reference

---

## Choosing the Right Level

### Use PCEP if:
- Student is learning Python basics
- First programming language
- Focus on syntax and simple concepts
- Avoid overwhelming with advanced topics

### Use PCAP if:
- Student knows Python fundamentals
- Learning OOP and modules
- Ready for intermediate concepts
- Default choice for most students

### Use PCPP if:
- Professional developer
- Preparing for advanced certification
- Need comprehensive analysis
- Want performance and security insights

---

## Multi-Language Support

All certification levels work with translation:

```bash
# PCEP in Spanish
python translation_cli.py -f code.py -l python --level PCEP -o es

# PCAP in Catalan
python translation_cli.py -f code.py -l python --level PCAP -o ca

# PCPP in Galician
python translation_cli.py -f code.py -l python --level PCPP -o gl

# PCEP in Basque
python translation_cli.py -f code.py -l python --level PCEP -o eu
```

---

## Benefits

1. **Appropriate Feedback**: Students receive feedback suitable for their level
2. **Avoid Overwhelm**: Beginners aren't confused by advanced concepts
3. **Progressive Learning**: Natural progression from PCEP → PCAP → PCPP
4. **Faster Evaluation**: Fewer agents = faster results for beginners
5. **Cost Effective**: Lower API costs for entry-level evaluations

---

## Technical Implementation

The system uses `certification_levels.py` to:
- Define active agents per level
- Specify focus areas
- List checks to skip
- Provide level descriptions

Agents are dynamically activated/deactivated in `translation_main.py` based on the selected level.

---

## Support

For questions or issues with certification levels, refer to:
- `certification_levels.py` - Level configuration
- `translation_main.py` - Agent activation logic
- `README.md` - General usage guide
