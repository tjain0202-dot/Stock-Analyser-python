$root = Split-Path -Parent $MyInvocation.MyCommand.Definition
& "$root\.venv\Scripts\python.exe" "$root\app.py"
