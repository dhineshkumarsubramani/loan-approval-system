"""
Quick Demo Script - Runs all versions and shows comparison
"""
import subprocess
import os

def run_version(version_name, directory):
    """Run a specific version"""
    print(f"\n{'='*60}")
    print(f"{version_name}")
    print(f"{'='*60}")
    
    os.chdir(directory)
    result = subprocess.run(['python', 'loan_approval.py'], 
                          capture_output=True, text=True)
    print(result.stdout)
    if result.stderr:
        print("STDERR:", result.stderr)
    os.chdir('..')

def main():
    print("LOAN APPROVAL SYSTEM - PROMPT ENGINEERING DEMO")
    print("Demonstrating the impact of prompt engineering on AI-generated code\n")
    
    # Run minimal version
    run_version("MINIMAL PROMPT (5 words -> 11 lines)", "minimal-prompt")
    
    # Run detailed version
    run_version("DETAILED PROMPT (80 words -> 125 lines)", "detailed-prompt")
    
    # Run contextual version
    run_version("CONTEXTUAL PROMPT (200 words + context -> 389 lines)", "contextual-prompt")
    
    print(f"\n{'='*60}")
    print("COMPARISON SUMMARY")
    print(f"{'='*60}")
    print("Version        | Prompt Words | Code Lines | Features")
    print("-" * 60)
    print("Minimal        |      5       |     11     |    2")
    print("Detailed       |     80       |    125     |    8")
    print("Contextual     |    200+      |    389     |   15")
    print()
    print("Growth: 35x more code, 7.5x more features from minimal to contextual")
    print("View detailed analysis: docs/prompt_comparison.md")

if __name__ == "__main__":
    main()