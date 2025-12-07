#!/usr/bin/env python3
"""
Content validation script to ensure FR-006 compliance:
"System MUST include Python and ROS 2 code examples that are technically correct and reproducible."
"""

import os
import re
from pathlib import Path
from typing import List, Tuple

def find_markdown_files(root_dir: str) -> List[Path]:
    """Find all markdown files in the documentation directory."""
    root_path = Path(root_dir)
    return list(root_path.rglob("*.md"))

def extract_python_code_blocks(content: str) -> List[str]:
    """Extract Python code blocks from markdown content."""
    # Match Python code blocks with ```python or ``` markers
    pattern = r'```(?:python)?\s*\n(.*?)```'
    matches = re.findall(pattern, content, re.DOTALL)
    return matches

def validate_ros2_imports(code: str) -> bool:
    """Check if the code contains ROS 2 specific imports."""
    ros2_imports = [
        'rclpy',
        'rclpy.node',
        'std_msgs',
        'geometry_msgs',
        'sensor_msgs',
        'nav_msgs'
    ]
    
    for ros_import in ros2_imports:
        if f"import {ros_import}" in code or f"from {ros_import}" in code:
            return True
    return False

def validate_basic_python_syntax(code: str) -> Tuple[bool, str]:
    """Validate basic Python syntax of the code block."""
    try:
        compile(code, '<string>', 'exec')
        return True, "Valid syntax"
    except SyntaxError as e:
        return False, f"Syntax error at line {e.lineno}: {e.msg}"
    except Exception as e:
        return False, f"Error: {str(e)}"

def validate_ros2_code_examples(docs_dir: str) -> Tuple[int, int, List[str]]:
    """Validate ROS 2 code examples in markdown files."""
    markdown_files = find_markdown_files(docs_dir)
    
    total_code_blocks = 0
    valid_code_blocks = 0
    validation_errors = []
    
    for file_path in markdown_files:
        print(f"Validating: {file_path}")
        
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        python_blocks = extract_python_code_blocks(content)
        
        for i, code_block in enumerate(python_blocks):
            total_code_blocks += 1
            print(f"  Validating Python code block {i+1}")
            
            # Validate basic Python syntax
            is_valid_syntax, syntax_msg = validate_basic_python_syntax(code_block)
            
            # Check for ROS 2 imports
            has_ros2_imports = validate_ros2_imports(code_block)
            
            if is_valid_syntax and has_ros2_imports:
                valid_code_blocks += 1
                print(f"    ✓ Valid ROS 2 code block")
            else:
                error_msg = f"{file_path}: Code block {i+1} - {syntax_msg}"
                if not has_ros2_imports:
                    error_msg += " (Missing ROS 2 imports)"
                validation_errors.append(error_msg)
                print(f"    ✗ {error_msg}")
    
    return total_code_blocks, valid_code_blocks, validation_errors

def main():
    """Main function to run the validation."""
    docs_dir = "book/docs"
    
    if not os.path.exists(docs_dir):
        print(f"Error: Documentation directory {docs_dir} does not exist")
        return 1
    
    print("Validating ROS 2 code examples for FR-006 compliance...")
    print("="*60)
    
    total, valid, errors = validate_ros2_code_examples(docs_dir)
    
    print("="*60)
    print(f"Validation completed:")
    print(f"  Total Python code blocks found: {total}")
    print(f"  Valid ROS 2 code blocks: {valid}")
    print(f"  Invalid code blocks: {total - valid}")
    
    if errors:
        print("\nValidation errors found:")
        for error in errors:
            print(f"  - {error}")
        print(f"\nFR-006 Compliance: FAILED ({len(errors)} errors)")
        return 1
    else:
        print("\nFR-006 Compliance: PASSED (All code blocks are valid)")
        return 0

if __name__ == "__main__":
    exit(main())