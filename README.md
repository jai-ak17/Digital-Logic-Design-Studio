# Digital Logic Design Studio

An educational Python + Streamlit platform for exploring core Digital Logic Design concepts.

## Features
- Number conversion: binary, octal, decimal and hexadecimal
- Binary ↔ Gray code conversion
- Seven logic gates and truth tables
- Half adder, full adder and 2:1 multiplexer
- D flip-flop and binary counter models
- Four-state traffic-light finite state machine (FSM)

## Requirements
- Python 3.9 or later
- Internet connection only if installing packages

## Run locally
```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Run tests
```bash
python -m unittest discover -s tests -v
```

## Project structure
- `app.py`: Streamlit user interface
- `modules/`: reusable logic and simulation modules
- `tests/`: automated unit tests
- `documentation/`: capstone report

## Scope and limitations
This is a software-based educational simulator. The flip-flop and counter are conceptual clock-step models; timing delays, propagation delay, metastability, electrical characteristics and physical hardware are not modelled. The traffic-light FSM is a classroom demonstration and must not be used to control real road infrastructure.

## Author
Student Name: ____________________
Course: Digital Logic Design
Institution: ____________________
# Digital-Logic-Design-Studio
Digital logic design capstone project
