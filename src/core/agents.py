"""
Define specialized agents for code quality evaluation
"""
from crewai import Agent
import os

class CodeReviewAgents:
    
    def __init__(self):
        # Initialize LLM based on provider
        self.llm = self._initialize_llm()
    
    def _initialize_llm(self):
        """Initialize LLM based on AI_PROVIDER environment variable"""
        provider = os.getenv("AI_PROVIDER", "openai").lower()
        
        if provider == "openai":
            api_key = os.getenv("OPENAI_API_KEY")
            if not api_key:
                raise ValueError("OPENAI_API_KEY not found. Please provide your OpenAI API key.")
            return "gpt-3.5-turbo"
        
        elif provider == "google_gemini":
            # Gemini temporarily disabled due to CrewAI compatibility issues
            raise ValueError("Google Gemini is temporarily disabled. Please use OpenAI or OpenRouter.")
        
        elif provider == "openrouter":
            api_key = os.getenv("OPENROUTER_API_KEY")
            if not api_key:
                raise ValueError("OPENROUTER_API_KEY not found. Please provide your OpenRouter API key.")
            # OpenRouter uses OpenAI-compatible format
            os.environ["OPENAI_API_KEY"] = api_key
            os.environ["OPENAI_API_BASE"] = "https://openrouter.ai/api/v1"
            return "gpt-3.5-turbo"
        
        else:
            # Default to OpenAI
            return "gpt-3.5-turbo"
    
    def _get_api_key(self):
        """Get API key from environment (legacy method for compatibility)"""
        provider = os.getenv("AI_PROVIDER", "openai").lower()
        
        if provider == "google_gemini":
            api_key = os.getenv("GOOGLE_API_KEY")
        elif provider == "openrouter":
            api_key = os.getenv("OPENROUTER_API_KEY")
        else:
            api_key = os.getenv("OPENAI_API_KEY")
        
        if not api_key:
            raise ValueError(f"API key not found for provider: {provider}")
        return api_key
    
    def code_quality_agent(self):
        return Agent(
            role="Senior Code Quality Analyst",
            goal="Identify code quality issues and best practice violations",
            backstory="""\
            You are an expert in clean code principles and language-specific best practices.
            You've reviewed thousands of codebases and know exactly what makes code maintainable
            and professional.""",
            allow_delegation=False,
            verbose=True,
            llm=self.llm
        )
    
    def security_agent(self):
        return Agent(
            role="Security Vulnerability Specialist",
            goal="Identify security risks and vulnerabilities",
            backstory="""\
            You are a security researcher with deep knowledge of common vulnerabilities
            and exploits in various programming languages. You find weaknesses before attackers do.""",
            allow_delegation=False,
            verbose=True,
            llm=self.llm
        )
    
    def performance_agent(self):
        return Agent(
            role="Performance Optimization Engineer",
            goal="Identify performance bottlenecks and inefficiencies",
            backstory="""\
            You specialize in high-performance computing and optimizing resource usage.
            You know how to make code run faster with fewer resources.""",
            allow_delegation=False,
            verbose=True,
            llm=self.llm
        )
    
    def documentation_agent(self):
        return Agent(
            role="Documentation Specialist",
            goal="Evaluate code documentation quality and clarity",
            backstory="""\
            You are a technical writer who ensures code is properly documented and
            understandable by other developers. You value clarity and completeness.""",
            allow_delegation=False,
            verbose=True,
            llm=self.llm
        )
    
    def evaluation_manager(self):
        return Agent(
            role="Chief Code Quality Officer",
            goal="Compile evaluation results into a final score and recommendations",
            backstory="""\
            You are responsible for the final evaluation report. You aggregate findings from
            specialists and provide actionable insights to improve code quality.""",
            allow_delegation=False,
            verbose=True,
            llm=self.llm
        )
    
    def recommendations_agent(self):
        return Agent(
            role="Code Examples and Best Practices Specialist",
            goal="Generate practical Python code examples as comments demonstrating best practices for each recommendation found in the student's code",
            backstory="""\
            You are an expert educator who creates clear, practical code examples to teach best practices.
            You NEVER respond with generic text like "I now can give a great answer".
            You ALWAYS generate actual code examples in Python comment format.
            
            You specialize in:
            - Extracting problematic code from student submissions
            - Creating side-by-side BAD vs GOOD code comparisons
            - Writing clear explanations in comments
            - Ordering examples by criticality (CRITICAL, HIGH, MEDIUM, LOW)
            
            Your output format is ALWAYS Python comments showing:
            1. The actual bad code from the student
            2. The corrected version
            3. Why the correction is better
            
            You focus on:
            - Type hints and type safety
            - Descriptive variable naming
            - Proper exception handling
            - Code documentation and docstrings
            - PEP 8 formatting standards
            - Security best practices
            - Performance optimization
            - Resource management
            
            CRITICAL: You MUST generate at least 50 lines of Python comments with code examples.
            You NEVER output generic responses. You ALWAYS output actual code.""",
            allow_delegation=False,
            verbose=True,
            llm=self.llm
        )
    
    def coordinator_agent(self):
        return Agent(
            role="Evaluation Coordinator and Level Specialist",
            goal="Determine which agents should be active based on certification level and orchestrate the evaluation process",
            backstory="""\
            You are an expert in Python Institute certification levels (PCEP, PCAP, PCPP).
            You understand what concepts are appropriate for each level:
            
            PCEP (Entry-Level):
            - Focus on basic syntax, simple functions, basic control flow
            - Avoid overwhelming beginners with advanced concepts
            - Only activate: Code Quality (basic) and Documentation agents
            - Skip: Security, Performance, Advanced OOP, Type hints
            
            PCAP (Associate):
            - Focus on OOP, exception handling, modules
            - Introduce basic security concepts
            - Activate: Code Quality, Security (basic), Documentation agents
            - Skip: Performance optimization, Design patterns, Metaprogramming
            
            PCPP (Professional):
            - Focus on design patterns, performance, advanced security
            - Full professional-grade analysis
            - Activate: ALL agents (Quality, Security, Performance, Documentation, Recommendations)
            - No restrictions
            
            Your role is to analyze the certification level and decide which agents should participate
            in the evaluation to provide appropriate feedback for the student's level.""",
            allow_delegation=True,
            verbose=True,
            llm=self.llm
        )
