# VS Code Quickstart for Paisabazaar EDA

1. Create a project folder and move:
   - `Paisabazaar_EDA_Template.ipynb`
   - `requirements.txt`
   - `eda_utils.py`
   - Your dataset at `data/raw/dataset-2.csv` (or update the path in the notebook).

2. Create & activate a virtual environment:
   - **Windows PowerShell**
     ```powershell
     py -m venv .venv
     .\.venv\Scripts\Activate.ps1
     python -m pip install --upgrade pip
     ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   python -m ipykernel install --user --name paisa-eda --display-name "paisa-eda"
   ```

4. Open the notebook in VS Code, select the `paisa-eda` kernel, and run cells top to bottom.
5. Export the notebook as HTML for submission (VS Code: `Export...`).
