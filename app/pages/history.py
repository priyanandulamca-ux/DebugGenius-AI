import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Analysis History",
    layout="wide"
)

st.title("Analysis History")

st.markdown("---")

csv_file = "database/history.csv"

if os.path.exists(csv_file):

    df = pd.read_csv(csv_file)

    if df.empty:

        st.info("No analysis history is available.")

    else:

        st.subheader("Saved Analysis Reports")

        st.dataframe(
            df,
            use_container_width=True
        )

        st.markdown("---")

        st.subheader("History Statistics")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Total Reports",
                len(df)
            )

        with col2:
            st.metric(
                "Languages Used",
                df["Language"].nunique()
            )

        with col3:
            st.metric(
                "Average Quality Score",
                f"{df['QualityScore'].mean():.1f}"
                if pd.api.types.is_numeric_dtype(df["QualityScore"])
                else "N/A"
            )

else:

    st.warning(
        "History file not found."
    )