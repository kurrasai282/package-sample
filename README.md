# Python Custom Packages Practice

A beginner project: run a calculator, then reuse its functions as a custom package in a small backend API.

## Requirements
- Python 3.10 or newer
- VS Code (recommended)

Check Python:
```bash
python --version
```
On Windows, you can also try `py --version`.

## 1. Open the project
1. Extract the ZIP file.
2. Open the extracted `python_custom_packages_practice` folder in VS Code.
3. Select Terminal > New Terminal.
4. Make sure the terminal is in the project root (the folder containing `main.py`).

## 2. Run the calculator (no extra packages required)
```bash
python main.py
```
On Windows, if needed:
```bash
py main.py
```
Choose an operation and enter two numbers.

## 3. Understand the custom package
`calculator_pkg` is a package because it contains `__init__.py`.
- `operations.py` contains the calculation functions.
- `__init__.py` exposes those functions when the package is imported.
- `main.py` imports the package and uses its functions.

## 4. Run the backend API (optional)
Create a virtual environment:

Windows PowerShell:
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Windows Command Prompt:
```bat
python -m venv .venv
.venv\Scripts\activate.bat
```

Install dependencies:
```bash
python -m pip install -r requirements.txt
```

Start the API from the project root:
```bash
python -m uvicorn backend.main:app --reload
```

Open `http://127.0.0.1:8000/docs` in your browser. Use `POST /calculate` with:
```json
{"operation": "add", "a": 10, "b": 5}
```
Expected response:
```json
{"operation": "add", "a": 10.0, "b": 5.0, "result": 15.0}
```
Stop the server with Ctrl+C.

## Common problems
- `python` is not recognized: try `py`; if neither works, install Python and enable Add Python to PATH.
- `No module named calculator_pkg`: run the command from the project root, not from inside the package folder.
- `No module named fastapi` or `uvicorn`: activate the virtual environment and install `requirements.txt`.
- Port 8000 is busy: add `--port 8001` and open `http://127.0.0.1:8001/docs`.
- Division by zero: the calculator reports a clear error.

## Practice
1. Add a `power(a, b)` function.
2. Add a `modulus(a, b)` function.
3. Add a `square(a)` function.
4. Add a `power` operation to the API.
