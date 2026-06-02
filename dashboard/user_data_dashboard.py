import streamlit as st
import pandas as pd
import numpy as np
from components.file_uploader import upload_excel_file, validate_dataframe, display_file_info
from services.user_data_service import UserDataAnalyzer, get_user_data, set_user_data, clear_user_data
from components.charts import line_chart
import plotly.express as px
import plotly.graph_objects as go


def show_user_data_dashboard():
    """Display interactive dashboard for user-uploaded data."""
    
    st.title("📊 Data Upload & Analysis")
    st.markdown("Upload your business data in Excel format and analyze it with our interactive tools.")
    
    tabs = st.tabs(["Upload Data", "Analysis", "Visualizations", "Raw Data"])
    
    with tabs[0]:
        show_upload_section()
    
    # Only show other tabs if data is uploaded
    user_data = get_user_data()
    
    if user_data is not None:
        with tabs[1]:
            show_analysis_section(user_data)
        
        with tabs[2]:
            show_visualization_section(user_data)
        
        with tabs[3]:
            show_raw_data_section(user_data)
    else:
        with tabs[1]:
            st.info("📤 Please upload data in the 'Upload Data' tab to see analysis.")
        
        with tabs[2]:
            st.info("📤 Please upload data in the 'Upload Data' tab to see visualizations.")
        
        with tabs[3]:
            st.info("📤 Please upload data in the 'Upload Data' tab to view raw data.")


def show_upload_section():
    """Handle data upload section."""
    
    st.subheader("Upload Your Excel File")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        uploaded_file = st.file_uploader(
            "Choose an Excel file",
            type=["xlsx", "xls"],
            key="user_data_upload"
        )
    
    with col2:
        if st.button("Clear Data", help="Clear uploaded data"):
            clear_user_data()
            st.rerun()
    
    if uploaded_file is not None:
        try:
            df = pd.read_excel(uploaded_file)
            
            if validate_dataframe(df):
                set_user_data(df)
                st.success(f"✅ Successfully uploaded {len(df):,} rows and {len(df.columns)} columns")
                
                with st.expander("📋 Preview"):
                    st.dataframe(df.head(10), use_container_width=True)
                
                display_file_info(df)
        
        except Exception as e:
            st.error(f"❌ Error reading file: {str(e)}")


def show_analysis_section(df: pd.DataFrame):
    """Display analysis of uploaded data."""
    
    st.subheader("Data Analysis")
    
    analyzer = UserDataAnalyzer()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Sales Analysis")
        sales_analysis = analyzer.analyze_sales_data(df)
        
        if "error" not in sales_analysis:
            st.metric(
                "Total Revenue",
                f"${sales_analysis['total_revenue']:,.2f}" if sales_analysis['total_revenue'] != 0 else "N/A"
            )
            st.metric(
                "Average Revenue",
                f"${sales_analysis['avg_revenue']:,.2f}" if sales_analysis['avg_revenue'] != 0 else "N/A"
            )
            st.metric(
                "Revenue Column Used",
                sales_analysis.get('revenue_column', 'N/A')
            )
        else:
            st.warning(sales_analysis.get("error", "Unable to analyze sales data"))
    
    with col2:
        st.markdown("#### Customer Analysis")
        customer_analysis = analyzer.analyze_customer_data(df)
        
        if "error" not in customer_analysis:
            st.metric(
                "Total Customers",
                f"{customer_analysis['total_customers']:,}"
            )
            if customer_analysis['churn_rate'] > 0:
                st.metric(
                    "Churn Rate",
                    f"{customer_analysis['churn_rate']:.1f}%"
                )
            st.metric(
                "Customer Column",
                customer_analysis.get('customer_column', 'N/A')
            )
        else:
            st.warning(customer_analysis.get("error", "Unable to analyze customer data"))
    
    st.markdown("#### Data Summary")
    summary = analyzer.get_summary_statistics(df)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Rows", summary['shape'][0])
    with col2:
        st.metric("Total Columns", summary['shape'][1])
    with col3:
        missing_count = sum(summary['missing_values'].values())
        st.metric("Missing Values", missing_count)
    
    with st.expander("📊 Detailed Statistics"):
        st.write("**Numeric Columns Summary:**")
        numeric_df = df.select_dtypes(include=[np.number])
        if not numeric_df.empty:
            st.dataframe(numeric_df.describe(), use_container_width=True)
        else:
            st.info("No numeric columns found in the data")


def show_visualization_section(df: pd.DataFrame):
    """Display visualizations of uploaded data."""
    
    st.subheader("Data Visualizations")
    
    # Get numeric and non-numeric columns
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    non_numeric_cols = df.select_dtypes(exclude=[np.number]).columns.tolist()
    
    if not numeric_cols:
        st.warning("No numeric columns available for visualization")
        return
    
    viz_type = st.radio(
        "Select Visualization Type",
        ["Distribution", "Time Series", "Scatter Plot", "Box Plot", "Correlation"],
        horizontal=True
    )
    
    if viz_type == "Distribution":
        col = st.selectbox("Select Column to Visualize", numeric_cols)
        fig = px.histogram(df, x=col, nbins=30, title=f"Distribution of {col}")
        st.plotly_chart(fig, use_container_width=True)
    
    elif viz_type == "Time Series" and len(df) > 1:
        col1, col2 = st.columns(2)
        with col1:
            x_col = st.selectbox("X-axis (Date/Time)", df.columns)
        with col2:
            y_col = st.selectbox("Y-axis", numeric_cols)
        
        try:
            fig = px.line(df, x=x_col, y=y_col, title=f"{y_col} over {x_col}")
            st.plotly_chart(fig, use_container_width=True)
        except Exception as e:
            st.error(f"Error creating chart: {str(e)}")
    
    elif viz_type == "Scatter Plot":
        col1, col2 = st.columns(2)
        with col1:
            x_col = st.selectbox("X-axis", numeric_cols)
        with col2:
            y_col = st.selectbox("Y-axis", numeric_cols)
        
        fig = px.scatter(df, x=x_col, y=y_col, title=f"{y_col} vs {x_col}")
        st.plotly_chart(fig, use_container_width=True)
    
    elif viz_type == "Box Plot":
        col = st.selectbox("Select Numeric Column", numeric_cols)
        
        if non_numeric_cols:
            group_col = st.selectbox("Group By (Optional)", ["None"] + non_numeric_cols)
            if group_col != "None":
                fig = px.box(df, x=group_col, y=col, title=f"Distribution of {col} by {group_col}")
            else:
                fig = px.box(df, y=col, title=f"Distribution of {col}")
        else:
            fig = px.box(df, y=col, title=f"Distribution of {col}")
        
        st.plotly_chart(fig, use_container_width=True)
    
    elif viz_type == "Correlation":
        if len(numeric_cols) > 1:
            corr_matrix = df[numeric_cols].corr()
            fig = px.imshow(corr_matrix, text_auto=True, title="Correlation Matrix")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Need at least 2 numeric columns for correlation analysis")


def show_raw_data_section(df: pd.DataFrame):
    """Display raw data with filtering options."""
    
    st.subheader("Raw Data View")
    
    # Add search/filter functionality
    col1, col2 = st.columns([3, 1])
    
    with col1:
        search_term = st.text_input("Search in data (all columns)")
    
    with col2:
        rows_to_show = st.selectbox("Rows to display", [10, 25, 50, 100, "All"])
    
    # Filter data
    filtered_df = df
    if search_term:
        mask = df.astype(str).apply(lambda x: x.str.contains(search_term, case=False)).any(axis=1)
        filtered_df = df[mask]
    
    # Display
    if rows_to_show == "All":
        st.dataframe(filtered_df, use_container_width=True)
    else:
        st.dataframe(filtered_df.head(int(rows_to_show)), use_container_width=True)
    
    # Download option
    csv = filtered_df.to_csv(index=False)
    st.download_button(
        "📥 Download as CSV",
        csv,
        "analysis_export.csv",
        "text/csv"
    )
