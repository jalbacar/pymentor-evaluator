"""
Generate recommendations file with code examples
"""
from datetime import datetime
import os

class RecommendationsGenerator:
    
    # Code examples for common recommendations
    CODE_EXAMPLES = {
        "type_hints": {
            "title": "Add Type Hints",
            "bad_example": """
# Bad: No type hints
def calculate_total(items, tax_rate):
    total = sum(items)
    return total * (1 + tax_rate)
""",
            "good_example": """
# Good: With type hints
from typing import List

def calculate_total(items: List[float], tax_rate: float) -> float:
    total = sum(items)
    return total * (1 + tax_rate)
"""
        },
        "variable_naming": {
            "title": "Use Descriptive Variable Names",
            "bad_example": """
# Bad: Poor variable names
def f(x, y):
    z = x + y
    return z * 2
""",
            "good_example": """
# Good: Descriptive names
def calculate_doubled_sum(first_number: int, second_number: int) -> int:
    sum_result = first_number + second_number
    return sum_result * 2
"""
        },
        "exception_handling": {
            "title": "Specific Exception Handling",
            "bad_example": """
# Bad: Broad exception handling
try:
    result = risky_operation()
except:
    print("Error occurred")
""",
            "good_example": """
# Good: Specific exception handling
try:
    result = risky_operation()
except ValueError as e:
    logger.error(f"Invalid value: {e}")
    raise
except IOError as e:
    logger.error(f"IO error: {e}")
    return None
"""
        },
        "documentation": {
            "title": "Add Docstrings and Comments",
            "bad_example": """
# Bad: No documentation
def process_data(data):
    filtered = [x for x in data if x > 0]
    return sum(filtered) / len(filtered)
""",
            "good_example": """
# Good: Well documented
def process_data(data: List[float]) -> float:
    \"\"\"
    Calculate the average of positive numbers in the dataset.
    
    Args:
        data: List of numerical values to process
        
    Returns:
        float: Average of positive values
        
    Raises:
        ValueError: If no positive values found
    \"\"\"
    filtered = [x for x in data if x > 0]
    if not filtered:
        raise ValueError("No positive values found")
    return sum(filtered) / len(filtered)
"""
        },
        "code_formatting": {
            "title": "Follow PEP 8 Style Guide",
            "bad_example": """
# Bad: Poor formatting
def myFunction(x,y,z):
    if x>0:return x+y+z
    else:return 0
""",
            "good_example": """
# Good: PEP 8 compliant
def my_function(x: int, y: int, z: int) -> int:
    if x > 0:
        return x + y + z
    else:
        return 0
"""
        },
        "security": {
            "title": "Avoid Security Vulnerabilities",
            "bad_example": """
# Bad: SQL injection vulnerability
def get_user(username):
    query = f"SELECT * FROM users WHERE username = '{username}'"
    return db.execute(query)
""",
            "good_example": """
# Good: Parameterized queries
def get_user(username: str):
    query = "SELECT * FROM users WHERE username = ?"
    return db.execute(query, (username,))
"""
        },
        "performance": {
            "title": "Optimize Performance",
            "bad_example": """
# Bad: Inefficient list operations
def find_duplicates(items):
    duplicates = []
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i] == items[j]:
                duplicates.append(items[i])
    return duplicates
""",
            "good_example": """
# Good: Using set for O(n) complexity
def find_duplicates(items: List[int]) -> List[int]:
    seen = set()
    duplicates = set()
    for item in items:
        if item in seen:
            duplicates.add(item)
        seen.add(item)
    return list(duplicates)
"""
        },
        "resource_management": {
            "title": "Proper Resource Management",
            "bad_example": """
# Bad: No resource cleanup
def read_file(filename):
    f = open(filename)
    data = f.read()
    return data
""",
            "good_example": """
# Good: Using context manager
def read_file(filename: str) -> str:
    with open(filename, 'r', encoding='utf-8') as f:
        data = f.read()
    return data
"""
        }
    }
    
    def generate_recommendations_file(self, results: dict, code: str, language: str):
        """
        Generate a recommendations file with code examples
        
        Args:
            results: Evaluation results dictionary
            code: Original code that was evaluated
            language: Programming language
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"recomendaciones_{timestamp}.py"
        
        content = self._build_file_content(results, code, language, timestamp)
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return filename
    
    def _build_file_content(self, results: dict, code: str, language: str, timestamp: str):
        """Build the content of the recommendations file"""
        
        content = f'''"""
Code Quality Recommendations
Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
Language: {language}
Overall Score: {results.get('score', 'N/A')}/100

This file contains recommendations for improving your code quality
with practical examples demonstrating best practices.
"""

# ============================================================================
# EVALUATION SUMMARY
# ============================================================================

SCORE = {results.get('score', 0)}
SUMMARY = """{results.get('summary', 'No summary available')}"""

# ============================================================================
# RECOMMENDATIONS
# ============================================================================

RECOMMENDATIONS = [
'''
        
        for i, rec in enumerate(results.get('recommendations', []), 1):
            content += f'    "{rec}",\n'
        
        content += ''']

# ============================================================================
# CRITICAL ISSUES
# ============================================================================

CRITICAL_ISSUES = [
'''
        
        for issue in results.get('critical_issues', []):
            content += f'    "{issue}",\n'
        
        content += ''']

# ============================================================================
# CODE EXAMPLES AND BEST PRACTICES
# ============================================================================

'''
        
        # Add relevant code examples based on recommendations
        for key, example in self.CODE_EXAMPLES.items():
            content += f'''
# {example["title"]}
# {"=" * 70}

{example["bad_example"]}

{example["good_example"]}

'''
        
        content += f'''
# ============================================================================
# ORIGINAL CODE EVALUATED
# ============================================================================

"""
{code}
"""

# ============================================================================
# DETAILED REPORT
# ============================================================================

DETAILED_REPORT = """
{results.get('detailed_report', 'No detailed report available')}
"""

# ============================================================================
# HOW TO USE THIS FILE
# ============================================================================

"""
This file contains:
1. Your evaluation score and summary
2. Specific recommendations for improvement
3. Critical issues that need immediate attention
4. Code examples showing bad vs good practices
5. Your original code for reference
6. Detailed analysis report

To improve your code:
1. Review each recommendation carefully
2. Study the code examples provided
3. Apply the best practices to your code
4. Address critical issues first
5. Re-run the evaluation to see improvements

For more information, refer to:
- PEP 8: https://pep8.org/
- Python Best Practices: https://docs.python-guide.org/
- Security Guidelines: https://owasp.org/
"""
'''
        
        return content

# Convenience function
def save_recommendations(results: dict, code: str, language: str) -> str:
    """
    Save recommendations to a timestamped file
    
    Args:
        results: Evaluation results
        code: Original code
        language: Programming language
        
    Returns:
        str: Filename of the generated recommendations file
    """
    generator = RecommendationsGenerator()
    return generator.generate_recommendations_file(results, code, language)
