"""
Project Verification Script
Run this script to verify your project setup is complete and correct
"""

import os
import sys

def check_file_exists(filepath, description):
    """Check if a file exists and print status"""
    exists = os.path.exists(filepath)
    status = "✓" if exists else "✗"
    print(f"{status} {description}: {filepath}")
    return exists

def check_directory_exists(dirpath, description):
    """Check if a directory exists and print status"""
    exists = os.path.isdir(dirpath)
    status = "✓" if exists else "✗"
    print(f"{status} {description}: {dirpath}")
    return exists

def main():
    print("="*70)
    print("TITANIC PROJECT VERIFICATION")
    print("="*70)
    print()
    
    all_checks_passed = True
    
    # Check main files
    print("📁 CHECKING MAIN PROJECT FILES...")
    print("-"*70)
    all_checks_passed &= check_file_exists("app.py", "Streamlit Application")
    all_checks_passed &= check_file_exists("requirements.txt", "Requirements File")
    all_checks_passed &= check_file_exists("README.md", "README Documentation")
    all_checks_passed &= check_file_exists("Titanic_hosted_webGUI_link.txt", "Submission Info File")
    all_checks_passed &= check_file_exists(".gitignore", "Git Ignore File")
    all_checks_passed &= check_file_exists("setup.sh", "Setup Script")
    all_checks_passed &= check_file_exists("QUICKSTART.txt", "Quick Start Guide")
    print()
    
    # Check model directory
    print("📂 CHECKING MODEL DIRECTORY...")
    print("-"*70)
    all_checks_passed &= check_directory_exists("model", "Model Directory")
    all_checks_passed &= check_file_exists("model/model_building.ipynb", "Jupyter Notebook")
    print()
    
    # Check model files (these are generated after running the notebook)
    print("🤖 CHECKING TRAINED MODEL FILES...")
    print("-"*70)
    model_trained = True
    model_trained &= check_file_exists("model/titanic_survival_model.pkl", "Trained Model")
    model_trained &= check_file_exists("model/scaler.pkl", "Feature Scaler")
    model_trained &= check_file_exists("model/label_encoder_sex.pkl", "Sex Label Encoder")
    model_trained &= check_file_exists("model/label_encoder_embarked.pkl", "Embarked Label Encoder")
    
    if not model_trained:
        print("\n⚠️  WARNING: Model files not found!")
        print("    Action Required: Run all cells in model/model_building.ipynb")
        print("    to generate the .pkl model files.")
    print()
    
    # Check if dependencies can be imported
    print("📦 CHECKING PYTHON DEPENDENCIES...")
    print("-"*70)
    dependencies = [
        'streamlit',
        'pandas',
        'numpy',
        'sklearn',
        'seaborn',
        'matplotlib',
        'joblib'
    ]
    
    dependencies_ok = True
    for dep in dependencies:
        try:
            __import__(dep)
            print(f"✓ {dep} is installed")
        except ImportError:
            print(f"✗ {dep} is NOT installed")
            dependencies_ok = False
    
    if not dependencies_ok:
        print("\n⚠️  WARNING: Some dependencies are missing!")
        print("    Action Required: Run 'pip install -r requirements.txt'")
    print()
    
    # Final summary
    print("="*70)
    print("VERIFICATION SUMMARY")
    print("="*70)
    
    if all_checks_passed and model_trained and dependencies_ok:
        print("✅ ALL CHECKS PASSED!")
        print("\nYour project is ready for:")
        print("  1. Local testing (run: streamlit run app.py)")
        print("  2. GitHub upload")
        print("  3. Web deployment")
        print("  4. Submission to Scorac.com")
    else:
        print("⚠️  SOME CHECKS FAILED!")
        print("\nPlease review the errors above and:")
        if not all_checks_passed:
            print("  - Ensure all required files are present")
        if not model_trained:
            print("  - Run model/model_building.ipynb to generate model files")
        if not dependencies_ok:
            print("  - Install missing dependencies: pip install -r requirements.txt")
    
    print()
    print("="*70)
    print("For detailed instructions, see QUICKSTART.txt or README.md")
    print("="*70)

if __name__ == "__main__":
    main()
