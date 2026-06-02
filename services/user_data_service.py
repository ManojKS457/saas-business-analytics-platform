import streamlit as st
import pandas as pd
from typing import Optional, Dict, Any
import numpy as np


class UserDataAnalyzer:
    """Analyze user-uploaded business data."""
    
    @staticmethod
    def analyze_sales_data(df: pd.DataFrame) -> Dict[str, Any]:
        """
        Analyze sales/revenue data from user file.
        
        Args:
            df: DataFrame with sales data
            
        Returns:
            Dictionary with analysis results
        """
        try:
            # Identify numeric columns for analysis
            numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
            
            if not numeric_cols:
                return {"error": "No numeric columns found for analysis"}
            
            # Look for revenue/sales column
            revenue_col = None
            for col in df.columns:
                if any(term in col.lower() for term in ["revenue", "sales", "amount", "total"]):
                    if df[col].dtype in [np.float64, np.int64]:
                        revenue_col = col
                        break
            
            if revenue_col is None:
                revenue_col = numeric_cols[0]
            
            return {
                "total_revenue": df[revenue_col].sum() if revenue_col else 0,
                "avg_revenue": df[revenue_col].mean() if revenue_col else 0,
                "max_revenue": df[revenue_col].max() if revenue_col else 0,
                "min_revenue": df[revenue_col].min() if revenue_col else 0,
                "revenue_column": revenue_col,
                "numeric_columns": numeric_cols
            }
        except Exception as e:
            return {"error": str(e)}
    
    @staticmethod
    def analyze_customer_data(df: pd.DataFrame) -> Dict[str, Any]:
        """
        Analyze customer data from user file.
        
        Args:
            df: DataFrame with customer data
            
        Returns:
            Dictionary with customer analysis
        """
        try:
            # Look for customer identifier column
            customer_col = None
            for col in df.columns:
                if any(term in col.lower() for term in ["customer", "customer_id", "id", "account"]):
                    customer_col = col
                    break
            
            if customer_col is None and len(df.columns) > 0:
                customer_col = df.columns[0]
            
            total_customers = df[customer_col].nunique() if customer_col else len(df)
            
            # Look for status column to calculate churn
            churn_col = None
            churn_rate = 0
            for col in df.columns:
                if any(term in col.lower() for term in ["churn", "status", "active"]):
                    churn_col = col
                    break
            
            if churn_col and df[churn_col].dtype == 'object':
                churn_count = (df[churn_col].str.lower() == "churned").sum() if df[churn_col].dtype == 'object' else 0
                churn_rate = (churn_count / len(df) * 100) if len(df) > 0 else 0
            
            return {
                "total_customers": total_customers,
                "customer_column": customer_col,
                "churn_rate": churn_rate,
                "churn_column": churn_col
            }
        except Exception as e:
            return {"error": str(e)}
    
    @staticmethod
    def get_summary_statistics(df: pd.DataFrame) -> Dict[str, Any]:
        """
        Get basic summary statistics for the data.
        
        Args:
            df: Input DataFrame
            
        Returns:
            Dictionary with summary statistics
        """
        numeric_df = df.select_dtypes(include=[np.number])
        
        return {
            "shape": df.shape,
            "columns": list(df.columns),
            "dtypes": df.dtypes.to_dict(),
            "missing_values": df.isnull().sum().to_dict(),
            "numeric_summary": numeric_df.describe().to_dict() if not numeric_df.empty else {}
        }


def get_user_data() -> Optional[pd.DataFrame]:
    """Get user-uploaded data from session state."""
    if "user_data" in st.session_state:
        return st.session_state.user_data
    return None


def set_user_data(df: pd.DataFrame):
    """Store user data in session state."""
    st.session_state.user_data = df


def clear_user_data():
    """Clear user data from session state."""
    if "user_data" in st.session_state:
        del st.session_state.user_data
