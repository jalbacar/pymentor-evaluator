"""
Define evaluation tasks for code quality agents
"""
from crewai import Task

class CodeReviewTasks:
    
    def quality_analysis_task(self, agent, code, language):
        return Task(
            description=f"""\
            Analyze the following {language} code for quality issues and best practice violations:
            
            {code}
            
            Identify:
            - Code smells
            - Style guide violations
            - Maintainability issues
            - Language-specific best practice violations
            
            Provide your findings with specific examples from the code.""",
            agent=agent,
            expected_output="A detailed report of quality issues found in the code"
        )
    
    def security_analysis_task(self, agent, code, language):
        return Task(
            description=f"""\
            Analyze the following {language} code for security vulnerabilities:
            
            {code}
            
            Identify:
            - Potential attack vectors
            - Insecure coding practices
            - Known vulnerability patterns
            - Data handling risks
            
            Provide your findings with specific examples from the code.""",
            agent=agent,
            expected_output="A detailed report of security vulnerabilities found in the code"
        )
    
    def performance_analysis_task(self, agent, code, language):
        return Task(
            description=f"""\
            Analyze the following {language} code for performance issues:
            
            {code}
            
            Identify:
            - Algorithmic inefficiencies
            - Memory management issues
            - Concurrency problems
            - I/O bottlenecks
            - Resource utilization concerns
            
            Provide your findings with specific examples from the code.""",
            agent=agent,
            expected_output="A detailed report of performance issues found in the code"
        )
    
    def documentation_analysis_task(self, agent, code, language):
        return Task(
            description=f"""\
            Analyze the following {language} code for documentation quality:
            
            {code}
            
            Evaluate:
            - Code comments quality and relevance
            - Function/method documentation
            - Explanation of complex logic
            - API documentation if applicable
            - Overall readability
            
            Provide your findings with specific examples from the code.""",
            agent=agent,
            expected_output="A detailed report of documentation issues found in the code"
        )
    
    def compile_results_task(self, agent, tasks, code, language):
        # Build specialist reports dynamically based on available tasks
        specialist_reports = []
        report_names = ['Quality analysis', 'Security analysis', 'Performance analysis', 'Documentation analysis', 'Other analysis']
        
        for i, task in enumerate(tasks):
            report_name = report_names[i] if i < len(report_names) else f'Analysis {i+1}'
            specialist_reports.append(f"- {report_name}: {{tasks[{i}].output}}")
        
        reports_text = '\n            '.join(specialist_reports)
        
        return Task(
            description=f"""\
            Compile the evaluation reports from all specialists into a final assessment:
            
            Code being evaluated ({language}):
            {code}
            
            Specialist reports:
            {reports_text}
            
            Your tasks:
            1. Calculate an overall quality score (0-100)
            2. Create prioritized recommendations for improvement (ORDERED BY CRITICALITY)
            3. Highlight critical issues needing immediate attention
            4. Provide a summary of key findings
            
            IMPORTANT: Order recommendations from MOST CRITICAL to LEAST CRITICAL.
            Format each recommendation as: "[PRIORITY] Title: Description"
            
            Priority levels: CRITICAL, HIGH, MEDIUM, LOW
            
            CRITICAL INSTRUCTIONS:
            1. You MUST output ONLY a valid JSON object
            2. Do NOT include any text before or after the JSON
            3. Do NOT include markdown code blocks (no ```)
            4. Do NOT include the word "Thought" or any reasoning
            5. Output ONLY the raw JSON object
            
            Output format:
            {{
                "score": 85,
                "summary": "Brief evaluation summary",
                "recommendations": [
                    "[CRITICAL] Add type hints: Functions lack type annotations which can lead to runtime errors",
                    "[HIGH] Use specific exception handling: Broad exception handling can hide critical errors",
                    "[MEDIUM] Improve variable naming: Use descriptive names instead of single letters"
                ],
                "critical_issues": ["list", "of", "critical issues"],
                "detailed_report": "Comprehensive evaluation report"
            }}
            
            Remember: Output ONLY the JSON object, nothing else. No explanations, no thoughts, just JSON.""",
            agent=agent,
            expected_output="A JSON string containing the final evaluation results",
            context=tasks
        )
    
    def recommendations_examples_task(self, agent, code, language, evaluation_results, output_lang='en'):
        # Language-specific labels
        language_labels = {
            'en': {
                'priority': 'PRIORITY',
                'recommendation': 'RECOMMENDATION',
                'problem': 'PROBLEM FOUND IN YOUR CODE',
                'corrected': 'CORRECTED CODE',
                'why': 'WHY IT IS BETTER'
            },
            'es': {
                'priority': 'PRIORIDAD',
                'recommendation': 'RECOMENDACIÓN',
                'problem': 'PROBLEMA ENCONTRADO EN TU CÓDIGO',
                'corrected': 'CÓDIGO CORREGIDO',
                'why': 'POR QUÉ ES MEJOR'
            },
            'ca': {
                'priority': 'PRIORITAT',
                'recommendation': 'RECOMANACIÓ',
                'problem': 'PROBLEMA TROBAT AL TEU CODI',
                'corrected': 'CODI CORREGIT',
                'why': 'PER QUÈ ÉS MILLOR'
            },
            'gl': {
                'priority': 'PRIORIDADE',
                'recommendation': 'RECOMENDACIÓN',
                'problem': 'PROBLEMA ATOPADO NO TEU CÓDIGO',
                'corrected': 'CÓDIGO CORREXIDO',
                'why': 'POR QUE É MELLOR'
            },
            'eu': {
                'priority': 'LEHENTASUNA',
                'recommendation': 'GOMENDIO',
                'problem': 'ZURE KODEAN AURKITUTAKO ARAZOA',
                'corrected': 'ZUZENDUTAKO KODEA',
                'why': 'ZERGATIK DA HOBEA'
            }
        }
        
        labels = language_labels.get(output_lang, language_labels['en'])
        
        return Task(
            description=f"""\
            CRITICAL: You MUST generate actual code examples. Do NOT respond with generic text.
            CRITICAL: Generate ALL text in the target language based on these labels.
            
            Target language: {output_lang}
            Use these exact labels in your output:
            - {labels['priority']}
            - {labels['recommendation']}
            - {labels['problem']}
            - {labels['corrected']}
            - {labels['why']}
            
            Code being evaluated ({language}):
            {code}
            
            Your MANDATORY task: Create at least 3-5 specific code examples showing BAD vs GOOD practices.
            
            STRICT REQUIREMENTS:
            1. Extract REAL problematic code from the provided code above
            2. Show the EXACT problem found and the EXACT corrected solution
            3. Order by criticality: CRITICAL > HIGH > MEDIUM > LOW
            4. Each example MUST include:
               - The actual bad code from the student
               - The corrected version
               - Explanation of why it's better (in {output_lang})
            
            DO NOT say "I now can give a great answer" or similar generic responses.
            YOU MUST OUTPUT ACTUAL CODE EXAMPLES IN PYTHON COMMENTS.
            ALL EXPLANATORY TEXT MUST BE IN {output_lang.upper()} LANGUAGE.
            
            For each issue found, create an example covering:
            - Type hints and type safety
            - Descriptive variable naming
            - Proper exception handling
            - Code documentation (docstrings)
            - PEP 8 formatting standards
            - Security best practices
            - Performance optimization
            - Resource management (context managers)
            
            OUTPUT FORMAT (MUST be valid Python comments using the labels above):
            
            # ============================================================================
            # {labels['priority']}: CRITICAL
            # {labels['recommendation']}: Add Type Hints to Functions
            # ============================================================================
            
            # {labels['problem']}:
            # def calculate_sum(a, b):
            #     x = a
            #     y = b
            #     result = x + y
            #     return result
            
            # {labels['corrected']}:
            # def calculate_sum(a: int, b: int) -> int:
            #     \"\"\"
            #     Calculate the sum of two integers.
            #     
            #     Args:
            #         a: First integer
            #         b: Second integer
            #     
            #     Returns:
            #         Sum of a and b
            #     \"\"\"
            #     result = a + b
            #     return result
            
            # {labels['why']}:
            # - Type hints (int, int) -> int help detect errors before execution
            # - Docstring explains what the function does
            # - Simpler and more direct code
            # - Better for static analysis tools
            
            REMEMBER: Write ALL explanations in {output_lang.upper()} language!
            
            Generate 3-5 examples based on ACTUAL code issues, ordered by priority.
            
            CRITICAL LANGUAGE REQUIREMENT:
            - ALL explanatory text MUST be in {output_lang.upper()} language
            - Use the labels provided above ({labels['problem']}, {labels['corrected']}, {labels['why']})
            - Code snippets stay in Python, but comments explaining them must be in {output_lang.upper()}
            
            REMEMBER: Your output must be ONLY Python comments with code examples.
            Start with: # ============================================================================
            DO NOT output "I now can give a great answer" or any generic text.
            OUTPUT MUST BE AT LEAST 50 LINES OF PYTHON COMMENTS WITH CODE EXAMPLES.
            
            FINAL CHECK: Are all your explanations in {output_lang.upper()}? If not, translate them NOW.""",
            agent=agent,
            expected_output=f"At least 50 lines of Python comments in {output_lang.upper()} language containing 3-5 code examples with BAD vs GOOD comparisons, ordered by priority (CRITICAL, HIGH, MEDIUM, LOW)"
        )
    
    def coordination_task(self, agent, cert_level, code, language):
        return Task(
            description=f"""\
            You must output ONLY a valid JSON object. No other text, no explanations, just JSON.
            
            Certification Level: {cert_level}
            
            Based on the level, output this exact JSON structure:
            
            For PCEP (Entry-Level):
            {{
                "certification_level": "PCEP",
                "active_agents": ["code_quality", "documentation", "recommendations"],
                "agent_instructions": {{
                    "code_quality": "Focus on basic syntax, variable naming, simple functions. Avoid advanced OOP, type hints, decorators.",
                    "documentation": "Check for basic comments and simple docstrings only.",
                    "recommendations": "Generate SIMPLE code examples for beginners. Focus on basic syntax improvements, variable naming, and simple functions. Avoid advanced concepts."
                }},
                "skip_topics": ["Advanced OOP", "Type hints", "Design patterns", "Performance", "Security", "Decorators", "Context managers"]
            }}
            
            For PCAP (Associate):
            {{
                "certification_level": "PCAP",
                "active_agents": ["code_quality", "security", "documentation", "recommendations"],
                "agent_instructions": {{
                    "code_quality": "Focus on OOP principles, exception handling, modules, basic type hints.",
                    "security": "Check for basic security issues only. Avoid advanced security topics.",
                    "documentation": "Check for proper docstrings and code organization.",
                    "recommendations": "Generate intermediate-level code examples. Focus on OOP, exception handling, and basic type hints. Include security basics."
                }},
                "skip_topics": ["Design patterns", "Performance profiling", "Metaprogramming", "Advanced security"]
            }}
            
            For PCPP (Professional):
            {{
                "certification_level": "PCPP",
                "active_agents": ["code_quality", "security", "performance", "documentation", "recommendations"],
                "agent_instructions": {{
                    "code_quality": "Full analysis including design patterns, advanced OOP, all best practices.",
                    "security": "Comprehensive security analysis including all vulnerabilities.",
                    "performance": "Full performance optimization analysis.",
                    "documentation": "Professional-grade documentation standards.",
                    "recommendations": "Generate advanced code examples with best practices."
                }},
                "skip_topics": []
            }}
            
            Output the JSON for level: {cert_level}
            IMPORTANT: Output ONLY the JSON object, nothing else.""",
            agent=agent,
            expected_output="JSON configuration with active agents and instructions"
        )
