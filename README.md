# Python File Organizer

Sort files into category folders based on file extensions.

## Features
- Simple command-line interface.
- Beginner-friendly Python code with functions and clear variable names.
- Includes a basic unit test.
- Uses Python's standard library; no external packages are required.

## Requirements
- Python 3.8 or newer.
- No third-party dependencies.

## Setup
Extract the ZIP, open a terminal in this folder, and run:

```bash
python -m venv .venv
```

Windows activation:
```bash
.venv\\Scripts\\activate
```

macOS/Linux activation:
```bash
source .venv/bin/activate
```

Install the listed requirements:
```bash
pip install -r requirements.txt
```

## Usage
Preview: `python src/main.py "C:/Users/YourName/Downloads"`

Move files: `python src/main.py "C:/Users/YourName/Downloads" --apply`

## Run tests
```bash
python -m unittest discover -s tests -v
```

## GitHub
Create a new GitHub repository, then upload the contents of this project folder.
