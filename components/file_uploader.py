import streamlit as st
import pandas as pd
from typing import Optional
import io


def upload_excel_file(label: str = "Upload Excel File", key: Optional[str] = None) -> Optional[pd.DataFrame]:
    """
    Create a file uploader component for Excel files.
    
    Args:
        label: Label for the uploader
        key: Streamlit session state key
        
    Returns:
        DataFrame if file uploaded, None otherwise
    """
    uploaded_file = st.file_uploader(
        label,
        type=["xlsx", "xls"],
        key=key,
        help="Upload an Excel file (.xlsx or .xls) with your business data"
    )
    
    if uploaded_file is not None:
        try:
            df = pd.read_excel(uploaded_file)
            return df
        except Exception as e:
            st.error(f"Error reading Excel file: {str(e)}")
            return None
    
    return None


def validate_dataframe(df: pd.DataFrame, required_columns: list = None) -> bool:
    """
    Validate uploaded dataframe has expected structure.
    
    Args:
        df: DataFrame to validate
        required_columns: List of required column names
        
    Returns:
        True if valid, False otherwise
    """
    if df is None or df.empty:
        st.error("Uploaded file is empty.")
        return False
    
    if required_columns:
        missing_cols = [col for col in required_columns if col not in df.columns]
        if missing_cols:
            st.error(f"Missing required columns: {', '.join(missing_cols)}")
            st.info(f"Expected columns: {', '.join(required_columns)}")
            return False
    
    return True


def display_file_info(df: pd.DataFrame):
    """
    Display information about the uploaded file.
    
    Args:
        df: DataFrame to display info for
    """
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Rows", len(df))
    
    with col2:
        st.metric("Columns", len(df.columns))
    
    with col3:
        st.metric("Memory Usage", f"{df.memory_usage(deep=True).sum() / 1024:.2f} KB")
    
    with st.expander("Column Information"):
        col_info = pd.DataFrame({
            "Column": df.columns,
            "Data Type": df.dtypes.astype(str),
            "Non-Null": df.count(),
            "Null": df.isnull().sum()
        })
        st.dataframe(col_info, use_container_width=True)
