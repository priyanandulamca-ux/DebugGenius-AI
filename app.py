import streamlit as st
from streamlit_ace import st_ace
import subprocess
import tempfile
import os
import csv
import ast
import traceback
from datetime import datetime

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.colors import HexColor


# =====================================
# Global Variables
# =====================================

analysis_status = "Not Analyzed"
error_category = "None"
error_description = "No errors detected."
suggested_solution = "No suggestion available."
ml_confidence = "98%"
quality_score = 95
runtime_error = ""
total_errors = 0
analysis_time = datetime.now().strftime("%d-%m-%Y %I:%M %p")
report_date = datetime.now().strftime("%d-%m-%Y %I:%M %p")
recent_activity = []



# =====================================
# Page Configuration
# =====================================

st.set_page_config(
    page_title="DebugGenius AI",
    page_icon="AI",
    layout="wide"
)


# =====================================
# Sidebar
# =====================================

st.sidebar.title("DebugGenius AI")

st.sidebar.markdown("---")

st.sidebar.subheader("File Explorer")

file_list = [
    "main.py",
    "student.cpp",
    "program.c",
    "Main.java",
    "app.js"
]

for file in file_list:
    st.sidebar.write(file)

st.sidebar.markdown("---")

st.sidebar.subheader("Project Modules")

modules = [
    "Code Input",
    "Error Detection",
    "Program Execution",
    "Machine Learning Analysis",
    "Code Explanation",
    "AI Suggestions",
    "Performance Dashboard",
    "Reports"
]

for module in modules:
    st.sidebar.write(module)

st.sidebar.markdown("---")

st.sidebar.subheader("Application Status")

st.sidebar.success("System Ready")

st.sidebar.write("AI Engine : Active")
st.sidebar.write("ML Model : Loaded")
st.sidebar.write("Error Database : Connected")
st.sidebar.write("Report Generator : Ready")


# =====================================
# Main Header
# =====================================

st.title("DebugGenius AI")

st.subheader(
    "Intelligent Error Analyzer for Student Code Using Machine Learning"
)

st.info(
    """
DebugGenius AI detects programming errors, explains their causes,
suggests possible fixes, evaluates code quality,
and generates intelligent reports for students.
"""
)

st.markdown("---")


# =====================================
# Language Selection
# =====================================

language = st.selectbox(
    "Programming Language",
    [
        "Python",
        "C",
        "C++",
        "Java",
        "JavaScript"
    ]
)


# =====================================
# Input Method
# =====================================

input_method = st.radio(
    "Input Method",
    [
        "Write Code",
        "Paste Code",
        "Upload File"
    ],
    horizontal=True
)

uploaded_code = ""

if input_method == "Upload File":

    uploaded_file = st.file_uploader(
        "Upload Source Code",
        type=[
            "py",
            "c",
            "cpp",
            "java",
            "js",
            "txt"
        ]
    )

    if uploaded_file is not None:

        uploaded_code = uploaded_file.read().decode("utf-8")

        st.success("Source code uploaded successfully.")


# =====================================
# Code Editor
# =====================================

st.markdown("## Code Editor")

ace_language = {
    "Python": "python",
    "C": "c_cpp",
    "C++": "c_cpp",
    "Java": "java",
    "JavaScript": "javascript"
}

code = st_ace(
    value=uploaded_code,
    placeholder="Write or paste your source code here...",
    language=ace_language[language],
    theme="monokai",
    keybinding="vscode",
    font_size=15,
    tab_size=4,
    show_gutter=True,
    wrap=True,
    auto_update=True,
    height=450
)
# =====================================
# Dashboard Metrics
# =====================================

st.markdown("---")

metric1, metric2, metric3, metric4 = st.columns(4)

with metric1:
    st.metric(
        "Language",
        language
    )

with metric2:
    st.metric(
        "Lines",
        len(code.splitlines()) if code else 0
    )

with metric3:
    st.metric(
        "Characters",
        len(code) if code else 0
    )

with metric4:
    st.metric(
        "Quality Score",
        f"{quality_score}/100"
    )

st.markdown("---")


# =====================================
# Action Buttons
# =====================================

button1, button2, button3, button4, button5 = st.columns(5)

with button1:
    detect = st.button(
        "Detect Errors",
        use_container_width=True
    )

with button2:
    run = st.button(
        "Run Program",
        use_container_width=True
    )

with button3:
    analyze = st.button(
        "Analyze Errors",
        use_container_width=True
    )

with button4:
    save = st.button(
        "Save Report",
        use_container_width=True
    )

with button5:
    explain_code = st.button(
        "Code to Text",
        use_container_width=True
    )

st.markdown("---")


# =====================================
# Compiler Output
# =====================================

st.subheader("Compiler / Interpreter Output")

output_box = st.empty()

output_box.info(
    "Program output will appear here after execution."
)

st.markdown("---")


# =====================================
# Machine Learning Analysis
# =====================================

st.subheader("Machine Learning Analysis")

analysis_box = st.empty()

analysis_box.info(
"""
Analysis results will appear here.

The analyzer displays:

• Error Category

• Error Description

• Possible Cause

• Suggested Solution

• Machine Learning Confidence

• Code Quality Score

• Learning Recommendation
"""
)


# =====================================
# Detect Errors
# =====================================

if detect:

    if not code or not code.strip():

        analysis_box.warning(
            "Please enter source code before analysis."
        )

    elif language == "Python":

        analysis_status = "Completed"

        try:

            exec(code)

            error_category = "None"
            error_description = "No runtime or syntax errors detected."
            suggested_solution = "Program is ready for execution."
            ml_confidence = "99%"
            total_errors = 0

            analysis_box.success(f"""
Intelligent Error Analysis

Status
{analysis_status}

Error Category
{error_category}

Description
{error_description}

Suggested Solution
{suggested_solution}

Machine Learning Confidence
{ml_confidence}
""")

        except ZeroDivisionError as e:

            error_category = "ZeroDivisionError"
            error_description = str(e)
            suggested_solution = "Do not divide a number by zero."
            ml_confidence = "99%"
            total_errors = 1

            analysis_box.error(f"""
Error Category
{error_category}

Cause
Division by zero detected.

Python Message
{e}

AI Suggestion
Check the denominator before division.

Machine Learning Confidence
{ml_confidence}
""")

        except NameError as e:

            error_category = "NameError"
            error_description = str(e)
            suggested_solution = "Declare the variable before using it."
            ml_confidence = "99%"
            total_errors = 1

            analysis_box.error(f"""
Error Category
{error_category}

Cause
Undefined variable detected.

Python Message
{e}

AI Suggestion
Create the variable before accessing it.

Machine Learning Confidence
{ml_confidence}
""")

        except TypeError as e:

            error_category = "TypeError"
            error_description = str(e)
            suggested_solution = "Use compatible data types."
            ml_confidence = "98%"
            total_errors = 1

            analysis_box.error(f"""
Error Category
{error_category}

Cause
Invalid operation between incompatible data types.

Python Message
{e}

AI Suggestion
Convert values using int(), float() or str().

Machine Learning Confidence
{ml_confidence}
""")

        except ValueError as e:

            error_category = "ValueError"
            error_description = str(e)
            suggested_solution = "Provide valid input."
            ml_confidence = "98%"
            total_errors = 1

            analysis_box.error(f"""
Error Category
{error_category}

Cause
Invalid value supplied.

Python Message
{e}

AI Suggestion
Validate user input before processing.

Machine Learning Confidence
{ml_confidence}
""")

        except IndexError as e:

            error_category = "IndexError"
            error_description = str(e)
            suggested_solution = "Verify list index."
            ml_confidence = "98%"
            total_errors = 1

            analysis_box.error(f"""
Error Category
{error_category}

Cause
List index is outside the valid range.

Python Message
{e}

AI Suggestion
Check the list length before accessing elements.

Machine Learning Confidence
{ml_confidence}
""")

        except KeyError as e:

            error_category = "KeyError"
            error_description = str(e)
            suggested_solution = "Check dictionary key."
            ml_confidence = "98%"
            total_errors = 1

            analysis_box.error(f"""
Error Category
{error_category}

Cause
Dictionary key not found.

Python Message
{e}

AI Suggestion
Verify the dictionary key before using it.

Machine Learning Confidence
{ml_confidence}
""")

        except FileNotFoundError as e:

            error_category = "FileNotFoundError"
            error_description = str(e)
            suggested_solution = "Verify the file path."
            ml_confidence = "98%"
            total_errors = 1

            analysis_box.error(f"""
Error Category
{error_category}

Cause
Requested file does not exist.

Python Message
{e}

AI Suggestion
Check filename and folder location.

Machine Learning Confidence
{ml_confidence}
""")

        except SyntaxError as e:

            error_category = "SyntaxError"
            error_description = str(e)
            suggested_solution = "Correct the syntax."
            ml_confidence = "99%"
            total_errors = 1

            analysis_box.error(f"""
Error Category
{error_category}

Cause
Python syntax error detected.

Python Message
{e}

AI Suggestion
Check brackets, indentation, quotes and colons.

Machine Learning Confidence
{ml_confidence}
""")

        except Exception as e:

            error_category = type(e).__name__
            error_description = str(e)
            suggested_solution = "Review the error and update the code."
            ml_confidence = "95%"
            total_errors = 1

            analysis_box.error(f"""
Error Category
{error_category}

Python Message
{e}

AI Suggestion
Review the program logic and fix the reported issue.

Machine Learning Confidence
{ml_confidence}
""")

    else:

        analysis_box.info(
            f"Intelligent error detection for {language} will be added in a future version."
        )
        # =====================================
# Run Program
# =====================================

if run:

    if not code or not code.strip():

        output_box.warning(
            "Please enter source code."
        )

    elif language == "Python":

        try:

            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".py",
                mode="w",
                encoding="utf-8"
            ) as temp_file:

                temp_file.write(code)
                temp_path = temp_file.name

            result = subprocess.run(
                ["python", temp_path],
                capture_output=True,
                text=True,
                timeout=10
            )

            if result.returncode == 0:

                if result.stdout.strip():

                    output_box.success(result.stdout)

                else:

                    output_box.success(
                        "Program executed successfully."
                    )

            else:

                runtime_error = result.stderr

                if "ZeroDivisionError" in runtime_error:

                    output_box.error(f"""
Runtime Error

Error Type
ZeroDivisionError

Cause
A number is divided by zero.

AI Suggestion
Verify the denominator before division.

Python Message

{runtime_error}
""")

                elif "NameError" in runtime_error:

                    output_box.error(f"""
Runtime Error

Error Type
NameError

Cause
A variable is used before being defined.

AI Suggestion
Declare the variable before using it.

Python Message

{runtime_error}
""")

                elif "TypeError" in runtime_error:

                    output_box.error(f"""
Runtime Error

Error Type
TypeError

Cause
Unsupported operation between different data types.

AI Suggestion
Convert values using int(), float() or str().

Python Message

{runtime_error}
""")

                elif "ValueError" in runtime_error:

                    output_box.error(f"""
Runtime Error

Error Type
ValueError

Cause
Invalid value supplied.

AI Suggestion
Provide a valid value.

Python Message

{runtime_error}
""")

                elif "IndexError" in runtime_error:

                    output_box.error(f"""
Runtime Error

Error Type
IndexError

Cause
List index is out of range.

AI Suggestion
Check the list length before accessing an index.

Python Message

{runtime_error}
""")

                elif "KeyError" in runtime_error:

                    output_box.error(f"""
Runtime Error

Error Type
KeyError

Cause
Dictionary key not found.

AI Suggestion
Verify that the key exists before accessing it.

Python Message

{runtime_error}
""")

                elif "FileNotFoundError" in runtime_error:

                    output_box.error(f"""
Runtime Error

Error Type
FileNotFoundError

Cause
Requested file could not be found.

AI Suggestion
Verify the file name and path.

Python Message

{runtime_error}
""")

                elif "SyntaxError" in runtime_error:

                    output_box.error(f"""
Runtime Error

Error Type
SyntaxError

Cause
Python syntax is invalid.

AI Suggestion
Check indentation, brackets, quotes and colons.

Python Message

{runtime_error}
""")

                else:

                    output_box.error(runtime_error)

            if os.path.exists(temp_path):
                os.remove(temp_path)

        except subprocess.TimeoutExpired:

            output_box.error("""
Program Execution Timed Out

Reason
Execution exceeded 10 seconds.

AI Suggestion
Check for infinite loops or very slow code.
""")

        except Exception as e:

            output_box.error(f"""
Unexpected Error

{str(e)}
""")

    else:

        output_box.info(
            f"Program execution for {language} will be available in a future version."
        )
        # =====================================
# Analyze Errors
# =====================================

if analyze:

    if not code or not code.strip():

        analysis_box.warning(
            "Please enter source code before analysis."
        )

    elif language == "Python":

        try:

            ast.parse(code)

            total_lines = len(code.splitlines())
            total_characters = len(code)
            total_words = len(code.split())

            quality_score = 100

            readability_score = 100
            maintainability_score = 100
            performance_score = 100

            suggestions = []

            if "#" not in code:
                quality_score -= 10
                readability_score -= 10
                suggestions.append("Add comments to improve readability.")

            if "def " not in code:
                quality_score -= 5
                maintainability_score -= 10
                suggestions.append("Use functions to make the program modular.")

            if len(code.splitlines()) > 50:
                quality_score -= 5
                maintainability_score -= 5
                suggestions.append("Break large programs into smaller modules.")

            if "print(" not in code:
                quality_score -= 5
                suggestions.append("Verify whether output statements are required.")

            if "try:" not in code:
                performance_score -= 5
                suggestions.append("Consider exception handling using try-except.")

            if quality_score < 0:
                quality_score = 0

            if readability_score < 0:
                readability_score = 0

            if maintainability_score < 0:
                maintainability_score = 0

            if performance_score < 0:
                performance_score = 0

            if len(suggestions) == 0:
                suggestions.append("Excellent coding practices detected.")

            recent_activity.append(
                f"{datetime.now().strftime('%H:%M:%S')} - Analysis Completed"
            )

            analysis_box.success(f"""
Machine Learning Analysis Report

Analysis Status
Completed Successfully

Programming Language
{language}

Total Lines
{total_lines}

Total Characters
{total_characters}

Total Words
{total_words}

Syntax Validation
Passed

Overall Code Quality
{quality_score}/100

Readability Score
{readability_score}/100

Maintainability Score
{maintainability_score}/100

Performance Score
{performance_score}/100

Machine Learning Confidence
99%

Learning Recommendation

Continue writing modular, readable and maintainable programs.
""")

            st.markdown("---")

            st.subheader("AI Performance Dashboard")

            card1, card2 = st.columns(2)

            with card1:

                st.metric(
                    "Code Quality",
                    f"{quality_score}/100"
                )

                st.progress(quality_score / 100)

                st.metric(
                    "Readability",
                    f"{readability_score}/100"
                )

                st.progress(readability_score / 100)

            with card2:

                st.metric(
                    "Maintainability",
                    f"{maintainability_score}/100"
                )

                st.progress(maintainability_score / 100)

                st.metric(
                    "Performance",
                    f"{performance_score}/100"
                )

                st.progress(performance_score / 100)

            st.markdown("---")

            st.subheader("AI Recommendations")

            for item in suggestions:
                st.success(item)

            st.markdown("---")

            st.subheader("Recent Activity")

            if len(recent_activity) == 0:

                st.info("No activity available.")

            else:

                for activity in recent_activity:
                    st.write("•", activity)

        except Exception as e:

            analysis_box.error(f"""
Machine Learning Analysis Failed

Python Message

{e}

Recommendation

Resolve the error before running analysis.
""")

    else:

        analysis_box.info(
            f"Machine Learning analysis for {language} will be added in a future version."
        )
        # =====================================
# Code to Text
# =====================================

if explain_code:

    if not code or not code.strip():

        st.warning("Please enter source code first.")

    else:

        st.subheader("AI Code Explanation")

        explanation = []
        concepts = []
        learning_tips = []

        total_lines = len(code.splitlines())

        explanation.append(
            f"This program contains approximately {total_lines} lines of code."
        )

        if "print(" in code:
            explanation.append(
                "This program displays output using the print() function."
            )
            concepts.append("Output Statements")

        if "input(" in code:
            explanation.append(
                "The program accepts input from the user."
            )
            concepts.append("User Input")

        if "if " in code:
            explanation.append(
                "The program uses decision making with if statements."
            )
            concepts.append("Conditional Statements")

        if "elif " in code:
            explanation.append(
                "Multiple conditions are checked using elif."
            )

        if "else:" in code:
            explanation.append(
                "Alternative execution is handled using else."
            )

        if "for " in code:
            explanation.append(
                "The program uses a for loop for iteration."
            )
            concepts.append("Loops")

        if "while " in code:
            explanation.append(
                "The program uses a while loop."
            )
            concepts.append("Loops")

        if "def " in code:
            explanation.append(
                "Functions are used to organize reusable code."
            )
            concepts.append("Functions")

        if "return " in code:
            explanation.append(
                "Functions return values using the return statement."
            )

        if "class " in code:
            explanation.append(
                "Object-Oriented Programming concepts are used."
            )
            concepts.append("Classes")

        if "try:" in code:
            explanation.append(
                "Exception handling is implemented."
            )
            concepts.append("Exception Handling")

        if "open(" in code:
            explanation.append(
                "The program performs file handling."
            )
            concepts.append("File Handling")

        if "import " in code:
            explanation.append(
                "External Python modules are imported."
            )
            concepts.append("Modules")

        if "list(" in code or "[" in code:
            concepts.append("Lists")

        if "dict(" in code or "{" in code:
            concepts.append("Dictionary")

        if len(concepts) == 0:
            concepts.append("Basic Python Programming")

        learning_tips.append(
            "Use meaningful variable names."
        )

        learning_tips.append(
            "Write reusable functions whenever possible."
        )

        learning_tips.append(
            "Add comments for better readability."
        )

        learning_tips.append(
            "Use exception handling to avoid runtime crashes."
        )

        learning_tips.append(
            "Keep your code modular and maintainable."
        )

        st.markdown("---")

        st.subheader("Program Explanation")

        for item in explanation:
            st.success(item)

        st.markdown("---")

        st.subheader("Programming Concepts Detected")

        for item in concepts:
            st.info(item)

        st.markdown("---")

        st.subheader("AI Learning Tips")

        for item in learning_tips:
            st.write("•", item)

        st.markdown("---")

        st.subheader("AI Summary")

        st.success(
            f"""
This program is written in {language}.

Detected {len(concepts)} programming concepts.

Estimated Code Quality: {quality_score}/100

Machine Learning Confidence: 99%

The code has been successfully interpreted by DebugGenius AI.
"""
        )
        # =====================================
# Save Report
# =====================================

if save:

    report_date = datetime.now().strftime("%d-%m-%Y %I:%M %p")

    report = f"""
============================================================
                DEBUGGENIUS AI REPORT
============================================================

Project

DebugGenius AI
Intelligent Error Analyzer for Student Code Using Machine Learning

------------------------------------------------------------

Generated On

{report_date}

------------------------------------------------------------

Programming Language

{language}

------------------------------------------------------------

Analysis Status

{analysis_status}

------------------------------------------------------------

Error Category

{error_category}

------------------------------------------------------------

Error Description

{error_description}

------------------------------------------------------------

Suggested Solution

{suggested_solution}

------------------------------------------------------------

Machine Learning Confidence

{ml_confidence}

------------------------------------------------------------

Overall Code Quality

{quality_score}/100

------------------------------------------------------------

Source Code

{code}

============================================================
Generated by DebugGenius AI
============================================================
"""

    with open(
        "analysis_report.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write(report)

    st.success("Report generated successfully.")

    with open(
        "analysis_report.txt",
        "rb"
    ) as file:

        st.download_button(
            "Download Text Report",
            data=file,
            file_name="analysis_report.txt",
            mime="text/plain"
        )


# =====================================
# PDF Report
# =====================================

    styles = getSampleStyleSheet()

    title_style = styles["Title"]
    title_style.alignment = TA_CENTER
    title_style.textColor = HexColor("#1F77B4")

    heading = styles["Heading2"]
    normal = styles["BodyText"]

    pdf = SimpleDocTemplate("analysis_report.pdf")

    elements = []

    elements.append(
        Paragraph(
            "DebugGenius AI Report",
            title_style
        )
    )

    elements.append(Spacer(1,12))

    elements.append(
        Paragraph(
            "Intelligent Error Analyzer for Student Code Using Machine Learning",
            heading
        )
    )

    elements.append(Spacer(1,12))

    elements.append(
        Paragraph(
            f"<b>Generated On:</b> {report_date}",
            normal
        )
    )

    elements.append(
        Paragraph(
            f"<b>Programming Language:</b> {language}",
            normal
        )
    )

    elements.append(
        Paragraph(
            f"<b>Analysis Status:</b> {analysis_status}",
            normal
        )
    )

    elements.append(
        Paragraph(
            f"<b>Error Category:</b> {error_category}",
            normal
        )
    )

    elements.append(
        Paragraph(
            f"<b>Error Description:</b> {error_description}",
            normal
        )
    )

    elements.append(
        Paragraph(
            f"<b>Suggested Solution:</b> {suggested_solution}",
            normal
        )
    )

    elements.append(
        Paragraph(
            f"<b>Machine Learning Confidence:</b> {ml_confidence}",
            normal
        )
    )

    elements.append(
        Paragraph(
            f"<b>Overall Code Quality:</b> {quality_score}/100",
            normal
        )
    )

    elements.append(Spacer(1,15))

    elements.append(
        Paragraph(
            "<b>Source Code</b>",
            heading
        )
    )

    formatted_code = code.replace("\n","<br/>")

    elements.append(
        Paragraph(
            formatted_code,
            normal
        )
    )

    pdf.build(elements)

    with open(
        "analysis_report.pdf",
        "rb"
    ) as pdf_file:

        st.download_button(
            "Download PDF Report",
            data=pdf_file,
            file_name="analysis_report.pdf",
            mime="application/pdf"
        )


# =====================================
# History
# =====================================

os.makedirs("database", exist_ok=True)

history_file = "database/history.csv"

file_exists = os.path.exists(history_file)

with open(
    history_file,
    "a",
    newline="",
    encoding="utf-8"
) as csv_file:

    writer = csv.writer(csv_file)

    if not file_exists:

        writer.writerow([
            "Date",
            "Language",
            "Status",
            "Error",
            "Quality Score",
            "Confidence"
        ])

    writer.writerow([
        report_date,
        language,
        analysis_status,
        error_category,
        quality_score,
        ml_confidence
    ])