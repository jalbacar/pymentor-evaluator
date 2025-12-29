"""
Python Institute Certification Levels Configuration
Defines which agents are active for each certification level
"""

# Python Institute Certification Levels
PYTHON_CERTIFICATION_LEVELS = {
    'PCEP': {
        'name': 'Python Certified Entry-Level Programmer',
        'description': 'Basic Python programming concepts',
        'active_agents': [
            'code_quality',
            'documentation',
            'recommendations'  # Always active to generate examples file
        ],
        'focus_areas': [
            'Basic syntax',
            'Variable naming',
            'Simple functions',
            'Basic control flow',
            'Code formatting (PEP 8 basics)'
        ],
        'skip_checks': [
            'Advanced OOP',
            'Design patterns',
            'Performance optimization',
            'Security vulnerabilities',
            'Type hints',
            'Decorators',
            'Context managers'
        ]
    },
    'PCAP': {
        'name': 'Python Certified Associate Programmer',
        'description': 'Intermediate Python with OOP and modules',
        'active_agents': [
            'code_quality',
            'security',
            'documentation',
            'recommendations'  # Always active to generate examples file
        ],
        'focus_areas': [
            'OOP principles',
            'Exception handling',
            'Modules and packages',
            'File operations',
            'Type hints (basic)',
            'Code organization',
            'PEP 8 compliance'
        ],
        'skip_checks': [
            'Advanced design patterns',
            'Performance profiling',
            'Metaprogramming',
            'Advanced security',
            'Concurrency',
            'Memory optimization'
        ]
    },
    'PCPP': {
        'name': 'Python Certified Professional Programmer',
        'description': 'Advanced Python with design patterns and optimization',
        'active_agents': [
            'code_quality',
            'security',
            'performance',
            'documentation',
            'recommendations'
        ],
        'focus_areas': [
            'Design patterns',
            'Advanced OOP',
            'Performance optimization',
            'Security best practices',
            'Testing strategies',
            'Concurrency',
            'Memory management',
            'Type hints (advanced)',
            'Functional programming',
            'Metaprogramming'
        ],
        'skip_checks': []
    }
}

DEFAULT_LEVEL = 'PCAP'

def get_active_agents(level: str = None) -> list:
    """Get list of active agents for a certification level"""
    if level is None:
        level = DEFAULT_LEVEL
    
    level = level.upper()
    if level not in PYTHON_CERTIFICATION_LEVELS:
        raise ValueError(f"Invalid certification level: {level}. Must be one of: PCEP, PCAP, PCPP")
    
    return PYTHON_CERTIFICATION_LEVELS[level]['active_agents']

def get_level_info(level: str) -> dict:
    """Get information about a certification level"""
    level = level.upper()
    if level not in PYTHON_CERTIFICATION_LEVELS:
        raise ValueError(f"Invalid certification level: {level}")
    
    return PYTHON_CERTIFICATION_LEVELS[level]

def should_skip_check(level: str, check_type: str) -> bool:
    """Check if a specific check should be skipped for a level"""
    level = level.upper()
    if level not in PYTHON_CERTIFICATION_LEVELS:
        return False
    
    skip_checks = PYTHON_CERTIFICATION_LEVELS[level]['skip_checks']
    return any(skip.lower() in check_type.lower() for skip in skip_checks)
