# DebugGenius AI

## Intelligent Error Analyzer for Student Code Using Machine Learning

### About the Project

DebugGenius AI is my MCA major project developed using Python and Streamlit. The main purpose of this project is to help students identify programming errors, understand why those errors occur, and receive suggestions to fix them. The application also analyzes code quality and generates reports that can be downloaded for future reference.

This project is designed to make debugging easier for beginners and improve their programming skills by providing clear explanations instead of only displaying compiler errors.

## Features

- Code editor with syntax highlighting
- Support for multiple programming languages
- Upload source code files
- Detect syntax and runtime errors
- Execute Python programs
- Machine learning based code analysis
- Code quality score
- AI-based code explanation
- Suggestions to improve code
- Generate text reports
- Generate PDF reports
- Save analysis history

## Technologies Used

- Python
- Streamlit
- Streamlit ACE Editor
- ReportLab
- Pandas
- NumPy
- Scikit-learn
- Matplotlib

## Project Structure

```
DebugGenius-AI
│
├── app.py
├── README.md
├── requirements.txt
├── app/
├── assets/
├── database/
├── docs/
├── models/
├── reports/
├── services/
├── src/
├── styles/
├── tests/
└── utils/
```

## Installation

Clone the repository.

```bash
git clone https://github.com/priyanandulamca-ux/DebugGenius-AI.git
```

Move to the project folder.

```bash
cd DebugGenius-AI
```

Install the required libraries.

```bash
pip install -r requirements.txt
```

Run the application.

```bash
streamlit run app.py
```

## How to Use

1. Select a programming language.
2. Write or upload source code.
3. Click **Detect Errors** to identify errors.
4. Click **Run Program** to execute the program.
5. Click **Analyze Errors** to view code analysis.
6. Generate reports if required.

## Future Improvements

In future, this project can be extended by adding:

- Support for more programming languages
- Deep learning based error prediction
- Online compiler integration
- Cloud deployment
- Voice assistant support
- Student performance analytics

## Author

Priya Nandula

Master of Computer Applications (MCA)

## License

This project was developed for academic purposes as part of the MCA major project.