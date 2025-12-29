import argparse
import asyncio
import json
from dotenv import load_dotenv
load_dotenv()

from src.core.evaluator import evaluate_code
from src.recommendations.generator import save_recommendations
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import box
from rich.progress import Progress, SpinnerColumn, TextColumn

console = Console()

def format_results(results):
    """Format results with rich library"""
    # Crear panel principal con puntuación y resumen
    score = results.get('score', 'N/A')
    summary = results.get('summary', 'N/A')
    
    main_panel = Panel(f"[bold]Score: {score}/100[/bold]\n[yellow]{summary}[/yellow]", 
                      title="CODE QUALITY EVALUATION RESULTS", 
                      border_style="green")
    console.print(main_panel)
    
    # Crear tabla para recomendaciones
    if results.get('recommendations'):
        rec_table = Table(title="Recommendations (Ordered by Priority)", box=box.ROUNDED)
        rec_table.add_column("#", style="cyan", no_wrap=True)
        rec_table.add_column("Priority", style="magenta", no_wrap=True)
        rec_table.add_column("Recommendation", style="white")
        
        for i, rec in enumerate(results.get('recommendations', []), 1):
            if isinstance(rec, str) and rec.startswith('['):
                # Nuevo formato con tag de prioridad: "[PRIORITY] Title: Description"
                import re
                match = re.match(r'\[(\w+)\]\s*(.+?):\s*(.+)', rec)
                if match:
                    priority = match.group(1)
                    title = match.group(2)
                    description = match.group(3)
                    
                    # Emoji según prioridad
                    priority_emoji = {
                        'CRITICAL': '🔴',
                        'HIGH': '🟠',
                        'MEDIUM': '🟡',
                        'LOW': '🟢'
                    }.get(priority, '⚪')
                    
                    # Formatear recomendación
                    rec_text = f"[bold]{title}[/bold]\n{description}"
                    rec_table.add_row(str(i), f"{priority_emoji} {priority}", rec_text)
                else:
                    # Si no coincide el patrón, mostrar como está
                    rec_table.add_row(str(i), "", rec)
            elif isinstance(rec, dict):
                # Formato de diccionario (por si acaso)
                priority = rec.get('priority', 'MEDIUM')
                title = rec.get('title', 'Recommendation')
                description = rec.get('description', '')
                
                priority_emoji = {
                    'CRITICAL': '🔴',
                    'HIGH': '🟠',
                    'MEDIUM': '🟡',
                    'LOW': '🟢'
                }.get(priority, '⚪')
                
                rec_text = f"[bold]{title}[/bold]\n{description}"
                rec_table.add_row(str(i), f"{priority_emoji} {priority}", rec_text)
            else:
                # Formato simple sin prioridad
                rec_table.add_row(str(i), "", str(rec))
        
        console.print(rec_table)
    
    # Crear tabla para problemas críticos
    if results.get('critical_issues'):
        issues_table = Table(title="Critical Issues", box=box.ROUNDED)
        issues_table.add_column("#", style="cyan", no_wrap=True)
        issues_table.add_column("Issue", style="white")
        
        for i, issue in enumerate(results.get('critical_issues', []), 1):
            issues_table.add_row(str(i), issue)
        
        console.print(issues_table)
    
    # Mostrar informe detallado
    if results.get('detailed_report'):
        detailed_panel = Panel(results.get('detailed_report', 'N/A'), 
                              title="Detailed Report", 
                              border_style="blue")
        console.print(detailed_panel)

async def run_evaluation_async(code, language, output_lang='en', verbose=False):
    """Run evaluation asynchronously with progress indicator"""
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console,
    ) as progress:
        progress.add_task(description="Evaluating code...", total=None)
        results = await asyncio.get_event_loop().run_in_executor(None, evaluate_code, code, language, output_lang)
    return results

def main():
    parser = argparse.ArgumentParser(description='Evaluate code quality using AI agents with translation and certification levels')
    parser.add_argument('-f', '--file', help='Path to code file to evaluate')
    parser.add_argument('-c', '--code', help='Code snippet to evaluate')
    parser.add_argument('-l', '--language', required=True, help='Programming language of the code')
    parser.add_argument('-o', '--output-lang', default='en', help='Output language (ISO code, e.g., es, ca, gl, eu)')
    parser.add_argument('--level', default='PCAP', choices=['PCEP', 'PCAP', 'PCPP'], 
                       help='Python certification level (PCEP=Entry, PCAP=Associate, PCPP=Professional). Default: PCAP')
    parser.add_argument('-v', '--verbose', action='store_true', help='Enable verbose output')
    parser.add_argument('-b', '--background', action='store_true', help='Run in background')
    
    args = parser.parse_args()
    
    if args.file:
        with open(args.file, 'r', encoding='utf-8') as f:
            code = f.read()
    elif args.code:
        code = args.code
    else:
        console.print("[red]Error:[/red] Please provide either a file (-f) or code snippet (-c)")
        return
    
    console.print(f"[bold]Evaluating {args.language} code...[/bold]")
    console.print(f"Output language: {args.output_lang}")
    console.print(f"Certification level: [cyan]{args.level}[/cyan]")
    
    if args.verbose:
        console.print(Panel("Code to evaluate:", expand=False))
        console.print(code)
        console.print("\n" + "="*50)
    
    # Ejecutar evaluación asíncrona
    if args.background:
        # Ejecutar en segundo plano
        console.print("[yellow]Running evaluation in background...[/yellow]")
        # En una implementación real, aquí se guardarían los resultados en un archivo o base de datos
        # y se mostraría un ID de seguimiento
        results = evaluate_code(code, args.language, args.output_lang, args.level)
        console.print("[green]Evaluation completed. Results saved.[/green]")
    else:
        # Ejecutar normalmente
        results = evaluate_code(code, args.language, args.output_lang, args.level)
        format_results(results)
    
    # Generar archivo de recomendaciones con timestamp usando el output del agente
    try:
        from datetime import datetime
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        recommendations_file = f"recomendaciones_{timestamp}.py"
        
        # Escapar strings para evitar errores sintácticos
        def escape_string(s):
            """Escape string for Python code"""
            if s is None:
                return ""
            return s.replace('\\', '\\\\').replace('"""', '\\"\\"\\"')
        
        # Construir contenido del archivo con los resultados del agente
        cert_level = results.get('certification_level', args.level)
        level_info = results.get('level_info', {})
        
        file_content = f'''"""
Code Quality Recommendations
Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
Language: {args.language}
Overall Score: {results.get('score', 'N/A')}/100
Certification Level: {cert_level} - {level_info.get('name', '')}

This file contains recommendations for improving your code quality
with practical examples demonstrating best practices.
Generated by AI agents working in parallel.

Active agents for {cert_level} level: {', '.join(level_info.get('active_agents', []))}
Focus areas: {', '.join(level_info.get('focus_areas', [])[:5])}
"""

# ============================================================================
# EVALUATION SUMMARY
# ============================================================================

SCORE = {results.get('score', 0)}

SUMMARY = """
{escape_string(results.get('summary', 'No summary available'))}
"""

# ============================================================================
# RECOMMENDATIONS (Ordered by Priority)
# ============================================================================

RECOMMENDATIONS = [
'''
        
        # Manejar recomendaciones con prioridad (nuevo formato) o sin prioridad (formato antiguo)
        import re
        recommendations = results.get('recommendations', [])
        for i, rec in enumerate(recommendations, 1):
            if isinstance(rec, str) and rec.startswith('['):
                # Formato con tag: "[PRIORITY] Title: Description"
                match = re.match(r'\[(\w+)\]\s*(.+?):\s*(.+)', rec)
                if match:
                    priority = match.group(1)
                    title = match.group(2)
                    description = match.group(3)
                    
                    # Emoji según prioridad
                    priority_emoji = {
                        'CRITICAL': '🔴',
                        'HIGH': '🟠',
                        'MEDIUM': '🟡',
                        'LOW': '🟢'
                    }.get(priority, '⚪')
                    
                    escaped_title = title.replace('"', '\\"')
                    escaped_desc = description.replace('"', '\\"')
                    file_content += f'    # {i}. {priority_emoji} [{priority}]\n'
                    file_content += f'    {{\n'
                    file_content += f'        "priority": "{priority}",\n'
                    file_content += f'        "title": "{escaped_title}",\n'
                    file_content += f'        "description": "{escaped_desc}"\n'
                    file_content += f'    }},\n'
                else:
                    # Si no coincide, guardar como string
                    escaped_rec = rec.replace('"', '\\"')
                    file_content += f'    "{escaped_rec}",\n'
            elif isinstance(rec, dict):
                # Formato de diccionario
                priority = rec.get('priority', 'MEDIUM')
                title = rec.get('title', 'Recommendation')
                description = rec.get('description', '')
                
                priority_emoji = {
                    'CRITICAL': '🔴',
                    'HIGH': '🟠',
                    'MEDIUM': '🟡',
                    'LOW': '🟢'
                }.get(priority, '⚪')
                
                escaped_title = title.replace('"', '\\"')
                escaped_desc = description.replace('"', '\\"')
                file_content += f'    # {i}. {priority_emoji} [{priority}]\n'
                file_content += f'    {{\n'
                file_content += f'        "priority": "{priority}",\n'
                file_content += f'        "title": "{escaped_title}",\n'
                file_content += f'        "description": "{escaped_desc}"\n'
                file_content += f'    }},\n'
            else:
                # Formato simple
                escaped_rec = str(rec).replace('"', '\\"')
                file_content += f'    "{escaped_rec}",\n'
        
        file_content += ''']

# ============================================================================
# CRITICAL ISSUES
# ============================================================================

CRITICAL_ISSUES = [
'''
        
        for issue in results.get('critical_issues', []):
            escaped_issue = issue.replace('"', '\\"')
            file_content += f'    "{escaped_issue}",\n'
        
        file_content += f''']

# ============================================================================
# DETAILED REPORT
# ============================================================================

DETAILED_REPORT = """
{escape_string(results.get('detailed_report', 'No detailed report available'))}
"""

# ============================================================================
# CODE EXAMPLES AND BEST PRACTICES
# ============================================================================
# Generated by the Recommendations Agent

'''
        
        # Añadir ejemplos de recomendaciones como comentario multilínea
        recommendations_examples = results.get('recommendations_examples', '# No examples generated')
        file_content += '"""\n'
        file_content += escape_string(str(recommendations_examples))
        file_content += '\n"""\n\n'
        
        file_content += f'''# ============================================================================
# ORIGINAL CODE EVALUATED
# ============================================================================

ORIGINAL_CODE = """
{escape_string(code)}
"""

# ============================================================================
# HOW TO USE THIS FILE
# ============================================================================

"""
This file contains:
1. Your evaluation score and summary
2. Specific recommendations for improvement
3. Critical issues that need immediate attention
4. Code examples showing bad vs good practices (generated by AI agent)
5. Your original code for reference
6. Detailed analysis report

To improve your code:
1. Review each recommendation carefully
2. Study the code examples provided by the AI agent
3. Apply the best practices to your code
4. Address critical issues first
5. Re-run the evaluation to see improvements

The code examples were generated in parallel by a specialized AI agent
that analyzes your code and creates practical, applicable examples.
"""
'''
        
        with open(recommendations_file, 'w', encoding='utf-8') as f:
            f.write(file_content)
        
        console.print(f"\n[bold green]✓[/bold green] Recommendations file generated: [cyan]{recommendations_file}[/cyan]")
        console.print(f"[dim]  Generated by AI agents working in parallel[/dim]")
    except Exception as e:
        console.print(f"\n[yellow]Warning: Could not generate recommendations file: {e}[/yellow]")

if __name__ == "__main__":
    main()
