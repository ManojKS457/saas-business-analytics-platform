# Architecture Overview - SaaS Analytics v2.0

## System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────┐
│                        User's Browser                                │
│                                                                      │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │
│  │  Light Mode  │  │  Dark Mode   │  │ Theme Prefs  │              │
│  │  (NEW)       │  │  (Updated)   │  │ Remembered   │              │
│  └──────────────┘  └──────────────┘  └──────────────┘              │
│         ↓                 ↓                   ↓                      │
│  ┌────────────────────────────────────────────────────┐             │
│  │        Professional Styling (assets/styles.css)    │             │
│  │                                                    │             │
│  │  • Light mode: White backgrounds, dark text      │             │
│  │  • Dark mode: Dark backgrounds, light text       │             │
│  │  • Responsive design                              │             │
│  │  • WCAG AA accessible                             │             │
│  └────────────────────────────────────────────────────┘             │
└─────────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────────┐
│                     Streamlit Application (app.py)                  │
│                                                                      │
│  ┌──────────────────────────────────────────────────────┐           │
│  │ Authentication Layer                                │           │
│  ├──────────────────────────────────────────────────────┤           │
│  │ • Google OAuth (google_auth.py)                     │           │
│  │ • Login/Signup (login.py, signup.py)               │           │
│  │ • Session Management (session_manager.py)           │           │
│  └──────────────────────────────────────────────────────┘           │
│                              ↓                                      │
│  ┌──────────────────────────────────────────────────────┐           │
│  │ Navigation (components/sidebar.py) - UPDATED       │           │
│  ├──────────────────────────────────────────────────────┤           │
│  │ [NEW] Upload & Analyze      ← Default page         │           │
│  │       Dashboard                                     │           │
│  │       Analytics                                     │           │
│  │       Revenue                                       │           │
│  │       Churn                                         │           │
│  │       Forecast                                      │           │
│  │       Reports                                       │           │
│  │       Settings                                      │           │
│  └──────────────────────────────────────────────────────┘           │
│                              ↓                                      │
│  ┌──────────────────────────────────────────────────────┐           │
│  │         Page Routing (Updated in app.py)            │           │
│  ├──────────────────────────────────────────────────────┤           │
│  │ [NEW] Upload & Analyze → user_data_dashboard.py    │           │
│  │       (Other pages route to their respective files) │           │
│  └──────────────────────────────────────────────────────┘           │
└─────────────────────────────────────────────────────────────────────┘
```

## Data Flow Architecture - NEW USER DATA DASHBOARD

```
┌─────────────────────────────────────────────────────────────────────┐
│                    User Uploads Excel File                          │
│                                                                      │
│              📤 Upload Data Tab (file_uploader.py)                 │
│                                                                      │
│  Upload Functions:                                                  │
│  ├── upload_excel_file() - Handles file upload                     │
│  ├── validate_dataframe() - Validates data structure              │
│  └── display_file_info() - Shows file statistics                  │
└──────────────────────────────┬──────────────────────────────────────┘
                               ↓
┌─────────────────────────────────────────────────────────────────────┐
│              File Storage in Session State                          │
│                                                                      │
│  st.session_state.user_data = DataFrame                            │
│                                                                      │
│  ✓ Private to user session                                         │
│  ✓ NOT mixed with system datasets                                  │
│  ✓ Auto-cleared on page refresh                                    │
└──────────────────────────────┬──────────────────────────────────────┘
                               ↓
┌─────────────────────────────────────────────────────────────────────┐
│           Data Analysis Service (user_data_service.py)             │
│                                                                      │
│  UserDataAnalyzer Class:                                           │
│  ├── analyze_sales_data()                                          │
│  │   ├── Auto-detect revenue column                               │
│  │   ├── Calculate total revenue                                  │
│  │   └── Calculate average revenue                                │
│  │                                                                 │
│  ├── analyze_customer_data()                                       │
│  │   ├── Auto-detect customer column                              │
│  │   ├── Count total customers                                    │
│  │   └── Calculate churn rate                                     │
│  │                                                                 │
│  └── get_summary_statistics()                                      │
│      ├── Basic stats (shape, dtypes)                              │
│      ├── Missing value analysis                                   │
│      └── Numeric column statistics                                │
└──────────────────────────────┬──────────────────────────────────────┘
                ┌──────────────┼──────────────┐
                ↓              ↓              ↓
        ┌──────────────┐ ┌──────────────┐ ┌──────────────┐
        │ Analysis Tab │ │ Visualize    │ │ Raw Data Tab │
        │              │ │ Tab          │ │              │
        │ • Sales Data │ │              │ │ • Search     │
        │ • Customer   │ │ • Histogram  │ │ • Filter     │
        │ • Summary    │ │ • Time Series│ │ • Export CSV │
        │ • Metrics    │ │ • Scatter    │ │              │
        │              │ │ • Box Plot   │ │              │
        │              │ │ • Corr Heat  │ │              │
        └──────────────┘ └──────────────┘ └──────────────┘
```

## File Organization - NEW COMPONENTS

```
SaaS Analytics Platform/
│
├── 🎨 Styling (Light Mode Support)
│   └── assets/
│       └── styles.css (UPDATED)
│           ├── Dark mode variables
│           ├── Light mode variables (@media query)
│           └── Component styling for both themes
│
├── 📤 File Upload System (NEW)
│   └── components/
│       └── file_uploader.py (NEW)
│           ├── upload_excel_file() - File uploader component
│           ├── validate_dataframe() - Data validation
│           └── display_file_info() - File statistics display
│
├── 📊 Data Analysis Engine (NEW)
│   └── services/
│       └── user_data_service.py (NEW)
│           ├── UserDataAnalyzer class
│           ├── Sales analysis methods
│           ├── Customer analysis methods
│           ├── Session state management
│           └── Summary statistics generation
│
├── 🎯 Interactive Dashboard (NEW)
│   └── dashboard/
│       └── user_data_dashboard.py (NEW)
│           ├── show_user_data_dashboard() - Main dashboard
│           ├── show_upload_section() - Upload Tab
│           ├── show_analysis_section() - Analysis Tab
│           ├── show_visualization_section() - Viz Tab
│           └── show_raw_data_section() - Raw Data Tab
│
├── 🗂️ Navigation (UPDATED)
│   ├── components/
│   │   └── sidebar.py (UPDATED - Added "Upload & Analyze")
│   └── app.py (UPDATED - Added routing + sidebar collapse)
│
└── 📚 Documentation (NEW)
    ├── CHANGES.md (Detailed technical changes)
    ├── QUICK_START.md (User guide)
    ├── SAMPLE_DATA.md (Excel templates)
    └── PROJECT_UPDATE.md (This overview)
```

## Session State Management

```
┌──────────────────────────────────────────────────────────────┐
│              Streamlit Session State                         │
│                                                              │
│  st.session_state = {                                        │
│      'logged_in': boolean,        # Auth status             │
│      'user': dict,                 # User info              │
│      'user_data': DataFrame,       # [NEW] Uploaded data   │
│      'other_session_vars': ...     # Existing vars          │
│  }                                                           │
│                                                              │
│  Functions:                                                  │
│  ├── get_user_data() - Retrieve from session               │
│  ├── set_user_data(df) - Store in session                  │
│  └── clear_user_data() - Clear from session                │
└──────────────────────────────────────────────────────────────┘
```

## Data Flow - Column Auto-Detection

```
Uploaded Excel File
        ↓
┌─────────────────────────────────────┐
│ Scan column names (case-insensitive)│
└─────────────────┬───────────────────┘
        ↓
┌─────────────────────────────────────────────────────────┐
│ Revenue Column Detection                                │
├─────────────────────────────────────────────────────────┤
│ Search for: "revenue", "sales", "amount", "total"      │
│ Pick first match, otherwise use first numeric column   │
└─────────────────┬───────────────────────────────────────┘
        ↓
┌─────────────────────────────────────────────────────────┐
│ Customer Column Detection                               │
├─────────────────────────────────────────────────────────┤
│ Search for: "customer", "id", "account", "customer_id" │
│ Pick first match, otherwise use first column           │
└─────────────────┬───────────────────────────────────────┘
        ↓
┌─────────────────────────────────────────────────────────┐
│ Churn Column Detection (Optional)                        │
├─────────────────────────────────────────────────────────┤
│ Search for: "churn", "status", "active"                 │
│ Calculate churn rate if found                           │
└─────────────────┬───────────────────────────────────────┘
        ↓
┌─────────────────────────────────────────────────────────┐
│ Return Analysis Dictionary                              │
├─────────────────────────────────────────────────────────┤
│ {                                                       │
│   'total_revenue': float,                              │
│   'total_customers': int,                              │
│   'churn_rate': float,                                 │
│   'column_names': [detected columns],                  │
│   'error': str (if any)                               │
│ }                                                       │
└─────────────────────────────────────────────────────────┘
```

## Visualization Pipeline

```
User Selects Chart Type
        ↓
┌────────────────────────────────────┐
│ Visualization Type Selection       │
├────────────────────────────────────┤
│ • Distribution (Histogram)         │
│ • Time Series (Line)               │
│ • Scatter Plot                     │
│ • Box Plot (Statistical)           │
│ • Correlation (Heatmap)            │
└────────────┬───────────────────────┘
        ↓
┌────────────────────────────────────┐
│ Column Selection                   │
├────────────────────────────────────┤
│ X-axis: [All columns]              │
│ Y-axis: [Numeric columns]          │
│ Group: [Optional categorical]      │
└────────────┬───────────────────────┘
        ↓
┌────────────────────────────────────┐
│ Plotly Chart Generation            │
├────────────────────────────────────┤
│ • px.histogram() / px.line()       │
│ • px.scatter() / px.box()          │
│ • px.imshow() [for correlation]    │
└────────────┬───────────────────────┘
        ↓
┌────────────────────────────────────┐
│ Display in Streamlit               │
├────────────────────────────────────┤
│ st.plotly_chart()                  │
│ (use_container_width=True)         │
└────────────────────────────────────┘
```

## Comparison: Before vs After

### BEFORE
```
┌─────────────────────────────┐
│ Pre-loaded Datasets         │
├─────────────────────────────┤
│ • SaaS Sales (CSV)         │
│ • Telco Churn (CSV)        │
│ • Combined in dashboards   │
│ • User cannot change data  │
│ • Limited to 2 datasets    │
└─────────────────────────────┘
```

### AFTER
```
┌──────────────────────────┐
│ User Uploads Excel File  │
├──────────────────────────┤
│ • Any Excel format       │
│ • Any data structure     │
│ • Auto-detected columns  │
│ • Full user control      │
│ • Unlimited datasets     │
│ • No mixing with system  │
│ • Rich visualizations    │
│ • Easy export            │
└──────────────────────────┘
```

---

## Security & Privacy

```
┌──────────────────────────────────────────────────────┐
│ User Data Privacy Architecture                       │
├──────────────────────────────────────────────────────┤
│                                                      │
│ Data Location: Browser Session State                │
│ ├── NOT stored on server                            │
│ ├── NOT sent to other users                         │
│ ├── NOT mixed with system data                      │
│ └── Cleared on session end or "Clear Data"         │
│                                                      │
│ Isolation:                                           │
│ ├── Each user has separate session                  │
│ ├── Different tab = different session               │
│ ├── Page refresh = data cleared                     │
│ └── Only visible in Analysis tabs                   │
│                                                      │
│ Export:                                              │
│ ├── CSV download (user's choice)                    │
│ ├── Data never stored on server                     │
│ ├── User controls what to export                    │
│ └── Filtered data respects user search              │
│                                                      │
└──────────────────────────────────────────────────────┘
```

---

**This architecture ensures that the SaaS Analytics Platform v2.0 is:**
- ✅ User-centric with full data control
- ✅ Secure with no data persistence on server
- ✅ Professional with light and dark mode support
- ✅ Interactive with rich visualizations
- ✅ Scalable for any Excel data format
