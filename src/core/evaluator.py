"""
Main entry point for code quality evaluation system with translation
"""
import asyncio
import json
from dotenv import load_dotenv
load_dotenv()

from crewai import Crew
from src.core.agents import CodeReviewAgents
from src.core.tasks import CodeReviewTasks
from src.translation.agents import TranslationAgents
from src.translation.tasks import TranslationTasks
from src.certification.levels import get_active_agents, get_level_info

async def translate_results_async(results, target_language):
    """
    Translate evaluation results using CrewAI translation agent
    """
    # If target language is English or not specified, return original results
    if not target_language or target_language.lower() in ['en', 'english', 'en-us', 'en-gb']:
        return results
    
    # Create translation agents and tasks
    translation_agents = TranslationAgents()
    translation_tasks = TranslationTasks()
    
    # Create translation agent
    translator_agent = translation_agents.translation_agent()
    
    # Create translation task
    translation_task = translation_tasks.translate_results_task(
        translator_agent, 
        json.dumps(results, indent=2), 
        target_language
    )
    
    # Form the translation crew
    translation_crew = Crew(
        agents=[translator_agent],
        tasks=[translation_task],
        verbose=True
    )
    
    # Execute translation task asynchronously
    loop = asyncio.get_event_loop()
    translation_output = await loop.run_in_executor(None, translation_crew.kickoff)
    
    # Get the translation result
    translation_result = translation_output.tasks_output[-1]
    
    # Extract the result string and clean it
    raw_translation = str(translation_result)
    raw_translation = raw_translation.replace('```json', '').replace('```', '').strip()
    
    # Try to parse the translated results as JSON
    try:
        translated_results = json.loads(raw_translation)
        return translated_results
    except json.JSONDecodeError:
        # If translation fails, return original results
        print(f"Warning: Translation to {target_language} failed, returning original results")
        return results

async def evaluate_code_async(code: str, language: str, output_lang: str = 'en', cert_level: str = 'PCAP'):
    """
    Evaluate code quality using CrewAI agents asynchronously with translation
    Uses a coordinator agent to orchestrate which agents should be active
    
    Args:
        code: Code to evaluate
        language: Programming language
        output_lang: Output language for translation
        cert_level: Certification level (PCEP, PCAP, PCPP)
    """
    agents = CodeReviewAgents()
    tasks = CodeReviewTasks()
    
    level_info = get_level_info(cert_level)
    
    print(f"\n📚 Certification Level: {cert_level} - {level_info['name']}")
    print(f"🤖 Coordinator agent will determine active agents...\n")
    
    # PHASE 1: Coordinator agent decides which agents to activate
    coordinator_agent = agents.coordinator_agent()
    coordination_task = tasks.coordination_task(coordinator_agent, cert_level, code, language)
    
    # Execute coordinator
    coordination_crew = Crew(
        agents=[coordinator_agent],
        tasks=[coordination_task],
        verbose=True
    )
    
    loop = asyncio.get_event_loop()
    coordination_output = await loop.run_in_executor(None, coordination_crew.kickoff)
    
    # Parse coordinator decision
    coordination_result = str(coordination_output.tasks_output[0])
    coordination_result = coordination_result.replace('```json', '').replace('```', '').strip()
    
    try:
        coordination_config = json.loads(coordination_result)
        active_agents_list = coordination_config.get('active_agents', get_active_agents(cert_level))
        agent_instructions = coordination_config.get('agent_instructions', {})
        skip_topics = coordination_config.get('skip_topics', [])
        
        print(f"✅ Coordinator decision:")
        print(f"   Active agents: {', '.join(active_agents_list)}")
        print(f"   Skip topics: {', '.join(skip_topics[:3])}...\n")
    except json.JSONDecodeError:
        # Fallback to static configuration
        print(f"⚠️  Coordinator failed, using static configuration")
        active_agents_list = get_active_agents(cert_level)
        agent_instructions = {}
        skip_topics = level_info.get('skip_checks', [])
    
    print(f"🎯 Final active agents: {', '.join(active_agents_list)}\n")
    
    # PHASE 2: Create agents based on coordinator's decision
    active_agents = []
    active_tasks = []
    
    # Quality agent (usually always active)
    if 'code_quality' in active_agents_list:
        quality_agent = agents.code_quality_agent()
        # Modify task description based on coordinator instructions
        quality_instruction = agent_instructions.get('code_quality', '')
        quality_task = tasks.quality_analysis_task(quality_agent, code, language)
        if quality_instruction:
            print(f"   📝 Code Quality focus: {quality_instruction[:80]}...")
        active_agents.append(quality_agent)
        active_tasks.append(quality_task)
    
    # Security agent (activated by coordinator for PCAP and above)
    if 'security' in active_agents_list:
        security_agent = agents.security_agent()
        security_instruction = agent_instructions.get('security', '')
        security_task = tasks.security_analysis_task(security_agent, code, language)
        if security_instruction:
            print(f"   🔒 Security focus: {security_instruction[:80]}...")
        active_agents.append(security_agent)
        active_tasks.append(security_task)
    else:
        print(f"   💤 Security agent: SLEEPING (not needed for {cert_level})")
    
    # Performance agent (activated by coordinator for PCPP only)
    if 'performance' in active_agents_list:
        perf_agent = agents.performance_agent()
        perf_instruction = agent_instructions.get('performance', '')
        perf_task = tasks.performance_analysis_task(perf_agent, code, language)
        if perf_instruction:
            print(f"   ⚡ Performance focus: {perf_instruction[:80]}...")
        active_agents.append(perf_agent)
        active_tasks.append(perf_task)
    else:
        print(f"   💤 Performance agent: SLEEPING (not needed for {cert_level})")
    
    # Documentation agent (usually always active)
    if 'documentation' in active_agents_list:
        docs_agent = agents.documentation_agent()
        docs_instruction = agent_instructions.get('documentation', '')
        docs_task = tasks.documentation_analysis_task(docs_agent, code, language)
        if docs_instruction:
            print(f"   📚 Documentation focus: {docs_instruction[:80]}...")
        active_agents.append(docs_agent)
        active_tasks.append(docs_task)
    
    # Manager agent (always active)
    manager_agent = agents.evaluation_manager()
    compile_task = tasks.compile_results_task(
        manager_agent, 
        active_tasks,
        code,
        language
    )
    active_agents.append(manager_agent)
    active_tasks.append(compile_task)
    
    # Recommendations agent (ALWAYS active - generates the recommendations file)
    recommendations_agent = agents.recommendations_agent()
    recommendations_instruction = agent_instructions.get('recommendations', 'Generate code examples appropriate for the certification level')
    recommendations_task = tasks.recommendations_examples_task(
        recommendations_agent,
        code,
        language,
        "Evaluation results will be available from the manager",
        output_lang  # Pass output language to generate examples in the correct language
    )
    print(f"   💡 Recommendations focus: {recommendations_instruction[:80]}...")
    active_agents.append(recommendations_agent)
    active_tasks.append(recommendations_task)
    
    print(f"\n🚀 Starting evaluation with {len(active_agents)} active agents...\n")
    
    # PHASE 3: Form the crew with active agents and tasks
    crew = Crew(
        agents=active_agents,
        tasks=active_tasks,
        verbose=True
    )
    
    # Execute tasks asynchronously
    loop = asyncio.get_event_loop()
    crew_output = await loop.run_in_executor(None, crew.kickoff)
    
    # Get the manager task output (second to last - recommendations is always last)
    manager_output = crew_output.tasks_output[-2]
    recommendations_output = crew_output.tasks_output[-1]
    
    # Extract the result string from the TaskOutput object
    # Convert TaskOutput to string and clean it
    raw_results = str(manager_output)
    # Remove JSON code block markers if present
    raw_results = raw_results.replace('```json', '').replace('```', '').strip()
    
    # Try to parse the results as JSON
    try:
        results = json.loads(raw_results)
    except json.JSONDecodeError:
        # Fallback to a default structure if parsing fails
        results = {
            "score": 0,
            "summary": "Evaluation failed: invalid output format",
            "recommendations": ["Check the manager agent's output"],
            "critical_issues": ["Invalid output format from manager agent"],
            "detailed_report": raw_results
        }
    
    # Translate results if needed
    if output_lang and output_lang.lower() != 'en':
        results = await translate_results_async(results, output_lang)
    
    # Add recommendations examples to results (always available)
    results['recommendations_examples'] = str(recommendations_output)
    
    # Add certification level info to results
    results['certification_level'] = cert_level
    results['level_info'] = level_info
    
    return results

def evaluate_code(code: str, language: str, output_lang: str = 'en', cert_level: str = 'PCAP'):
    """
    Synchronous wrapper for async evaluation
    
    Args:
        code: Code to evaluate
        language: Programming language
        output_lang: Output language
        cert_level: Certification level (PCEP, PCAP, PCPP)
    """
    return asyncio.run(evaluate_code_async(code, language, output_lang, cert_level))
