# Stock Analyser

## Setup

1. Open the project in VS Code.
2. Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

3. Install dependencies if needed:

```powershell
python -m pip install -r requirements.txt
```

## Run the app

Use one of these commands:

```powershell
python app.py
```
```
run_app.bat
```

Or launch from VS Code using the `Run Stock Analyser` debug configuration.

## Notes

- The project is configured to use `\.venv\Scripts\python.exe`.
- If VS Code still uses the wrong interpreter, open the command palette and select `Python: Select Interpreter` then choose `.venv`.
