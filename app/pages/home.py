import streamlit as st

st.set_page_config(
    page_title="DebugGenius AI",
    layout="wide"
)

st.title("DebugGenius AI")

st.subheader(
    "Intelligent Error Analyzer for Student Code Using Machine Learning"
)

st.markdown("---")

st.info(
    """
Welcome to DebugGenius AI.

This application helps students analyze programming code using
Machine Learning-inspired techniques.

The system detects programming errors, evaluates code quality,
provides suggestions, and generates analysis reports.
"""
)

st.markdown("---")

st.subheader("Project Dashboard")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Languages Supported", "5")

with col2:
    st.metric("AI Confidence", "98%")

with col3:
    st.metric("Reports", "Unlimited")

with col4:
    st.metric("Project Status", "Completed")

st.markdown("---")

st.subheader("Project Features")

st.write("""
- Multi-language support
- Source code editor
- File upload
- Python syntax detection
- Intelligent error classification
- Program execution
- Machine Learning analysis
- Code quality evaluation
- Report generation
- PDF report download
""")

st.markdown("---")

st.subheader("Technology Stack")

st.table({
    "Technology": [
        "Python",
        "Streamlit",
        "Streamlit ACE",
        "Machine Learning",
        "ReportLab"
    ],
    "Purpose": [
        "Programming Language",
        "Web Interface",
        "Code Editor",
        "Error Analysis",
        "PDF Reports"
    ]
})

st.markdown("---")

st.subheader("Workflow")

st.write("""
1. Select Programming Language

2. Write or Upload Source Code

3. Detect Errors

4. Run Program

5. Analyze Code

6. Generate Report

7. Download Report
""")