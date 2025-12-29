"""
Main entry point for code quality evaluation system
"""
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env

from crewai import Crew
from agents import CodeReviewAgents
from tasks import CodeReviewTasks
from typing import Dict, Any
import json


def evaluate_code(code: str, language: str) -> Dict[str, Any]:
    """
    Evaluate code quality using CrewAI agents
    
    Args:
        code: Code snippet to evaluate
        language: Programming language of the snippet
    
    Returns:
        dict: Evaluation results with score and recommendations
    """
    agents = CodeReviewAgents()
    tasks = CodeReviewTasks()
    
    # Create agents
    quality_agent = agents.code_quality_agent()
    security_agent = agents.security_agent()
    perf_agent = agents.performance_agent()
    docs_agent = agents.documentation_agent()
    manager_agent = agents.evaluation_manager()
    
    # Create tasks
    quality_task = tasks.quality_analysis_task(quality_agent, code, language)
    security_task = tasks.security_analysis_task(security_agent, code, language)
    perf_task = tasks.performance_analysis_task(perf_agent, code, language)
    docs_task = tasks.documentation_analysis_task(docs_agent, code, language)
    compile_task = tasks.compile_results_task(
        manager_agent, 
        [quality_task, security_task, perf_task, docs_task],
        code,
        language
    )
    
    # Form the crew
    crew = Crew(
        agents=[quality_agent, security_agent, perf_agent, docs_agent, manager_agent],
        tasks=[quality_task, security_task, perf_task, docs_task, compile_task],
        verbose=True
    )
    
    # Execute tasks
    crew_output = crew.kickoff()
    
    # Get the manager task output (last task in the list)
    manager_output = crew_output.tasks_output[-1]
    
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
    
    return results
