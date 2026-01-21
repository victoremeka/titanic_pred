# TITANIC PROJECT - COMMAND REFERENCE GUIDE

## Quick Commands Cheat Sheet

### 1. INITIAL SETUP
```bash
# Navigate to project directory
cd /path/to/Titanic_Project_yourName_matricNo

# Install all dependencies
pip install -r requirements.txt

# Verify project setup
python verify_project.py
```

### 2. TRAIN THE MODEL
```bash
# Start Jupyter Notebook
jupyter notebook

# Then open: model/model_building.ipynb
# Run: Cell → Run All

# Or use Jupyter Lab
jupyter lab model/model_building.ipynb
```

### 3. RUN WEB APPLICATION LOCALLY
```bash
# Start Streamlit app
streamlit run app.py

# App will open at: http://localhost:8501

# Stop the app: Ctrl+C
```

### 4. GIT & GITHUB
```bash
# Initialize Git repository
git init

# Add all files
git add .

# Commit changes
git commit -m "Initial commit: Titanic Survival Prediction System"

# Add remote repository (replace <your-repo-url>)
git remote add origin <your-repo-url>

# Push to GitHub
git branch -M main
git push -u origin main

# Check status
git status

# View remote URL
git remote -v
```

### 5. CREATE GITHUB REPOSITORY
```bash
# Option A: Using GitHub CLI (if installed)
gh repo create Titanic_Project_YourName_YourMatricNo --public
gh repo view --web

# Option B: Manual (go to github.com)
# 1. Click "New repository"
# 2. Name: Titanic_Project_YourName_YourMatricNo
# 3. Don't initialize with README
# 4. Click "Create repository"
# 5. Follow the "push an existing repository" instructions
```

### 6. UPDATE & REDEPLOY
```bash
# After making changes
git add .
git commit -m "Description of changes"
git push

# Streamlit Cloud will auto-deploy from GitHub
```

### 7. CHECK PYTHON ENVIRONMENT
```bash
# Check Python version
python --version

# List installed packages
pip list

# Check specific package
pip show streamlit

# Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Linux/Mac
venv\Scripts\activate     # On Windows
```

### 8. TROUBLESHOOTING COMMANDS
```bash
# Reinstall all dependencies
pip install -r requirements.txt --force-reinstall

# Clear pip cache
pip cache purge

# Update pip
pip install --upgrade pip

# Check for import errors
python -c "import streamlit; import pandas; import sklearn; print('All imports OK')"

# Test model loading
python -c "import joblib; model = joblib.load('model/titanic_survival_model.pkl'); print('Model loaded successfully')"
```

### 9. FILE OPERATIONS
```bash
# List all files
ls -la

# Check file sizes
du -sh *

# View file contents
cat requirements.txt

# Count lines in a file
wc -l app.py

# Find large files
find . -type f -size +1M

# Verify model files exist
ls -lh model/*.pkl
```

### 10. DEPLOYMENT SPECIFIC

#### Streamlit Cloud
```bash
# No commands needed - deploy via web interface at:
# https://share.streamlit.io
```

#### Render.com
```bash
# Build Command (in Render dashboard):
pip install -r requirements.txt

# Start Command (in Render dashboard):
streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```

#### PythonAnywhere
```bash
# In PythonAnywhere Bash console:
pip install --user -r requirements.txt
streamlit run app.py
```

### 11. TESTING
```bash
# Verify project structure
python verify_project.py

# Run Python script to test model
python -c "
import joblib
import pandas as pd

# Load model components
model = joblib.load('model/titanic_survival_model.pkl')
scaler = joblib.load('model/scaler.pkl')
le_sex = joblib.load('model/label_encoder_sex.pkl')
le_embarked = joblib.load('model/label_encoder_embarked.pkl')

# Test prediction
test_data = pd.DataFrame({
    'pclass': [1],
    'sex': [0],
    'age': [29],
    'fare': [100],
    'embarked': [0]
})

prediction = model.predict(scaler.transform(test_data))
print(f'Prediction: {\"Survived\" if prediction[0] == 1 else \"Did Not Survive\"}')
"
```

### 12. JUPYTER NOTEBOOK COMMANDS
```bash
# Install Jupyter (if not installed)
pip install jupyter

# Start Jupyter Notebook
jupyter notebook

# Start Jupyter Lab
jupyter lab

# Convert notebook to Python script
jupyter nbconvert --to python model/model_building.ipynb

# Convert notebook to HTML
jupyter nbconvert --to html model/model_building.ipynb

# Run notebook from command line
jupyter nbconvert --to notebook --execute model/model_building.ipynb
```

### 13. PACKAGE MANAGEMENT
```bash
# Generate requirements.txt from current environment
pip freeze > requirements.txt

# Install from requirements.txt
pip install -r requirements.txt

# Upgrade all packages
pip list --outdated
pip install --upgrade [package-name]

# Uninstall a package
pip uninstall [package-name]
```

### 14. CLEANING UP
```bash
# Remove Python cache files
find . -type d -name "__pycache__" -exec rm -rf {} +
find . -type f -name "*.pyc" -delete

# Remove Jupyter checkpoints
find . -type d -name ".ipynb_checkpoints" -exec rm -rf {} +

# Clear Streamlit cache (if exists)
rm -rf .streamlit/
```

### 15. PROJECT ARCHIVE
```bash
# Create ZIP archive for submission
zip -r Titanic_Project_YourName_YourMatricNo.zip . -x "*.git*" "*__pycache__*" "*.pyc" "*venv*"

# Create tar.gz archive
tar -czf Titanic_Project_YourName_YourMatricNo.tar.gz --exclude='.git' --exclude='__pycache__' --exclude='*.pyc' --exclude='venv' .

# List contents of ZIP
unzip -l Titanic_Project_YourName_YourMatricNo.zip
```

## Common Workflows

### First Time Setup
```bash
cd /path/to/project
pip install -r requirements.txt
jupyter notebook  # Run model/model_building.ipynb (all cells)
streamlit run app.py  # Test locally
```

### Deploy to GitHub + Streamlit Cloud
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin <your-github-url>
git push -u origin main
# Then go to share.streamlit.io and deploy
```

### Update After Changes
```bash
git add .
git commit -m "Updated [description]"
git push
# Auto-deploys if using Streamlit Cloud
```

### Complete Verification Before Submission
```bash
python verify_project.py
streamlit run app.py  # Test functionality
git status  # Ensure all files committed
# Check deployed URL is working
# Update Titanic_hosted_webGUI_link.txt
```

## Environment Variables (if needed)

```bash
# Set Python path (if needed)
export PYTHONPATH="${PYTHONPATH}:/path/to/project"

# Set Streamlit port
export STREAMLIT_SERVER_PORT=8501

# For deployment
export PORT=8501
```

## Useful Python One-Liners

```python
# Test imports
python -c "import streamlit, pandas, sklearn, joblib; print('OK')"

# Check versions
python -c "import streamlit; print(f'Streamlit: {streamlit.__version__}')"

# Verify model files
python -c "import os; print([f for f in os.listdir('model') if f.endswith('.pkl')])"

# Quick model test
python -c "import joblib; m = joblib.load('model/titanic_survival_model.pkl'); print(type(m))"
```

## Notes

- Replace `yourName` and `matricNo` with your actual name and matriculation number
- Replace `<your-repo-url>` with your actual GitHub repository URL
- Commands are for Linux/Mac; adjust for Windows if needed (e.g., use `dir` instead of `ls`)
- Always run commands from the project root directory
- Use virtual environments to avoid package conflicts

## Quick Reference Links

- Streamlit Docs: https://docs.streamlit.io
- Scikit-learn: https://scikit-learn.org
- GitHub Guides: https://guides.github.com
- Streamlit Cloud: https://share.streamlit.io
- Render.com: https://render.com
- PythonAnywhere: https://www.pythonanywhere.com

---
Last Updated: January 2026
