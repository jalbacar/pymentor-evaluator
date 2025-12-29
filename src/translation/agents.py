"""
Define specialized translation agents for code quality evaluation results
"""
from crewai import Agent
import os

class TranslationAgents:
    
    # ISO-639 language code mapping
    ISO_639_LANGUAGES = {
        'en': 'English',
        'es': 'Spanish (Español)',
        'ca': 'Catalan (Català)',
        'gl': 'Galician (Galego)',
        'eu': 'Basque (Euskara)',
        'fr': 'French (Français)',
        'de': 'German (Deutsch)',
        'it': 'Italian (Italiano)',
        'pt': 'Portuguese (Português)'
    }
    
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
            os.environ["OPENAI_API_KEY"] = api_key
            os.environ["OPENAI_API_BASE"] = "https://openrouter.ai/api/v1"
            return "gpt-3.5-turbo"
        
        else:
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
    
    def get_language_name(self, iso_code):
        """Get full language name from ISO-639 code"""
        return self.ISO_639_LANGUAGES.get(iso_code.lower(), iso_code)
    
    def translation_agent(self):
        return Agent(
            role="Multilingual Technical Translator (ISO-639 Expert)",
            goal="Translate technical code evaluation results accurately using ISO-639 language codes while preserving meaning and context",
            backstory="""\
            You are an expert technical translator with deep knowledge of programming concepts and terminology.
            You specialize in translating code quality evaluation reports while maintaining technical accuracy.
            You understand the nuances of different languages and can adapt technical content appropriately.
            
            You are an expert in ISO-639 language codes and always identify the correct language before translating:
            - en: English
            - es: Spanish (Español)
            - ca: Catalan (Català) - spoken in Catalonia, Valencia, and Balearic Islands
            - gl: Galician (Galego) - spoken in Galicia
            - eu: Basque (Euskara) - spoken in Basque Country and parts of Navarre
            - fr: French (Français)
            - de: German (Deutsch)
            - it: Italian (Italiano)
            - pt: Portuguese (Português)
            
            You always verify the ISO-639 code before translating to ensure accuracy.""",
            allow_delegation=False,
            verbose=True,
            llm=self.llm
        )
