"""
Define translation tasks for code quality evaluation results
"""
from crewai import Task

class TranslationTasks:
    
    # ISO-639 language code to full name mapping
    ISO_639_MAPPING = {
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
    
    def translate_results_task(self, agent, results, target_language):
        # Get the full language name from ISO-639 code
        language_name = self.ISO_639_MAPPING.get(target_language.lower(), target_language)
        
        return Task(
            description=f"""\
            IMPORTANT: You are translating to {language_name} (ISO-639 code: {target_language})
            
            First, verify the ISO-639 language code:
            - en: English
            - es: Spanish (Español)
            - ca: Catalan (Català)
            - gl: Galician (Galego)
            - eu: Basque (Euskara)
            - fr: French (Français)
            - de: German (Deutsch)
            - it: Italian (Italiano)
            - pt: Portuguese (Português)
            
            Target language for this translation: {language_name} (code: {target_language})
            
            Translate the following code evaluation results to {language_name}:
            
            Evaluation Results:
            {results}
            
            Translation Guidelines:
            1. VERIFY you are translating to the correct language based on ISO-639 code: {target_language}
            2. Maintain technical accuracy of all programming terms and concepts
            3. Preserve the JSON structure and field names (do not translate keys)
            4. Adapt terminology appropriately for {language_name} technical context
            5. Keep the numerical score as is
            6. Ensure translations are natural and fluent in {language_name}
            7. Maintain the same level of detail and clarity as the original
            8. For regional languages (ca, gl, eu), use the appropriate regional terminology
            
            Output ONLY the translated JSON results with the same structure as the original.""",
            agent=agent,
            expected_output=f"A JSON string containing the evaluation results translated to {language_name} with the same structure as the original"
        )
