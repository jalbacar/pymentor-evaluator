"""
Command Line Interface for code quality evaluation
"""
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env

import argparse
from main import evaluate_code


def main():
    parser = argparse.ArgumentParser(
        description='Evaluate code quality using AI agents',
        formatter_class=argparse.RawTextHelpFormatter
    )
    
    # Input options
    parser.add_argument('--code', '-c', type=str, 
                        help='Direct code snippet to evaluate')
    parser.add_argument('--file', '-f', type=str, 
                        help='Path to file containing code to evaluate')
    parser.add_argument('--language', '-l', type=str, required=True,
                        help='Programming language of the code (e.g., python, javascript)')
    parser.add_argument('--verbose', '-v', action='store_true',
                        help='Show detailed evaluation report')
    
    args = parser.parse_args()
    
    # Get code content
    if args.file:
        with open(args.file, 'r') as f:
            code = f.read()
    elif args.code:
        code = args.code
    else:
        parser.error('Either --code or --file must be provided')
    
    # Run evaluation
    print(f"\nEvaluating {args.language} code...\n")
    results = evaluate_code(code, args.language)
    
    # Display results
    print(f"\n{'='*50}")
    print(f"Code Quality Score: {results['score']}/100")
    print(f"{'='*50}\n")
    
    if results['critical_issues']:
        print("🚨 Critical Issues:")
        for issue in results['critical_issues']:
            print(f"  • {issue}")
        print()
    
    print("✅ Recommendations:")
    for rec in results['recommendations']:
        print(f"  • {rec}")
    
    if args.verbose:
        print(f"\n{'='*50}")
        print("📝 Detailed Report:")
        print(results['detailed_report'])
        print(f"{'='*50}")


if __name__ == "__main__":
    main()
