# SaaS Business Analytics & Prediction Platform

A professional, production-ready analytics platform combining **AWS SaaS sales data** with **IBM Telco churn analytics** to deliver revenue intelligence, customer retention insights, and predictive forecasting.

## Features

✅ **Professional Dark-Themed UI** — Built with Streamlit and custom CSS  
✅ **Google OAuth Integration** — Seamless sign-in with Google  
✅ **Database-Backed Authentication** — Email/password login with bcrypt hashing  
✅ **Revenue Analytics** — SaaS sales by region, product performance, profit margins  
✅ **Churn Prediction** — ML-powered customer retention analysis  
✅ **Revenue Forecasting** — 6-month linear regression projections  
✅ **Executive Reports** — PDF generation with key metrics  
✅ **Email Notifications** — Alerts for churn risks, weekly reports, verification  
✅ **Responsive Dashboard** — Multi-page analytics with Plotly charts  

## Tech Stack

- **Frontend:** Streamlit, Plotly, HTML/CSS
- **Backend:** Python, SQLAlchemy, FastAPI-ready
- **Database:** SQLite (local), PostgreSQL (production)
- **Authentication:** Google OAuth2, bcrypt, Authlib
- **ML:** scikit-learn, joblib
- **Deployment:** Render, Gunicorn
- **Email:** SMTP (Gmail/SendGrid compatible)

## Quick Start

### Prerequisites

- Python 3.11+
- Git
- pip

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd saas-business-analytics-platform
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   source venv/bin/activate  # macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   ```
   
   Add your credentials:
   ```
   DATABASE_URL=sqlite:///./saas_analytics.db
   GOOGLE_CLIENT_ID=your_google_client_id
   GOOGLE_CLIENT_SECRET=your_google_client_secret
   OAUTH_REDIRECT_URI=http://localhost:8501
   SMTP_SERVER=smtp.gmail.com
   SMTP_PORT=587
   SMTP_EMAIL=your_email@gmail.com
   SMTP_PASSWORD=your_app_password
   ```

5. **Run locally**
   ```bash
   streamlit run app.py
   ```

   Open `http://localhost:8501` in your browser.

## Project Structure

```
saas-business-analytics-platform/
├── app.py                           # Main Streamlit entry point
├── requirements.txt                 # Python dependencies
├── render.yaml                      # Render deployment config
├── .env                             # Environment variables (local)
├── .gitignore                       # Git ignore rules
│
├── authentication/                  # Auth module
│   ├── login.py                     # Email/password login
│   ├── signup.py                    # User registration
│   ├── google_auth.py               # Google OAuth flow
│   └── session_manager.py           # Session state management
│
├── dashboard/                       # Dashboard pages
│   ├── dashboard_home.py            # Home metrics & KPIs
│   ├── analytics_dashboard.py       # Revenue & churn analytics
│   ├── revenue_dashboard.py         # Revenue intelligence
│   ├── churn_dashboard.py           # Churn analysis
│   ├── forecast_dashboard.py        # Revenue forecasting
│   └── reports_dashboard.py         # Comparison reports
│
├── components/                      # Reusable UI components
│   ├── sidebar.py                   # Navigation menu
│   ├── charts.py                    # Chart templates
│   └── theme.py                     # Styling utilities
│
├── services/                        # Business logic
│   ├── auth_service.py              # Password hashing
│   ├── data_service.py              # Dataset loading & summary
│   ├── analytics_service.py         # Analytics calculations
│   ├── prediction_service.py        # ML predictions
│   ├── report_service.py            # Report generation
│   └── email_service.py             # Email sending
│
├── database/                        # Database layer
│   ├── db_connection.py             # SQLAlchemy setup
│   ├── models.py                    # User & data models
│   ├── queries.py                   # Database queries
│   └── init_db.py                   # DB initialization
│
├── email/                           # Email module
│   ├── smtp_client.py               # SMTP connection
│   ├── email_templates.py           # Template rendering
│   ├── send_alert.py                # Churn alerts
│   ├── send_report.py               # Weekly reports
│   ├── send_verification.py         # Email verification
│   └── send_reset_password.py       # Password reset
│
├── ml_models/                       # ML training & prediction
│   ├── predict.py                   # Prediction functions
│   ├── train_churn.py               # Churn model training
│   ├── train_forecast.py            # Forecast model training
│   └── saved_models/                # Trained model files
│
├── utils/                           # Utility functions
│   ├── helpers.py                   # CSS/HTML loading
│   └── constants.py                 # App constants
│
├── assets/                          # Static assets
│   ├── styles.css                   # Dark theme CSS
│   ├── templates/                   # HTML templates
│   ├── email_templates/             # Email HTML
│   └── index.html                   # Landing page
│
├── datasets/                        # Data
│   └── raw/
│       ├── saas_sales.csv           # AWS SaaS sales (9,994 rows)
│       └── telco_customer_churn.csv # IBM Telco churn (7,043 rows)
│
└── reports/                         # Generated reports
    ├── pdf/
    ├── excel/
    └── csv/
```

## Usage

### 1. Login/Signup
- Create an account with email/password
- Or sign in with Google OAuth
- Database-backed user storage with bcrypt hashing

### 2. Dashboard
- View KPIs: Total Revenue, Profit, Customers, Churn Rate
- Monthly revenue trends from AWS SaaS dataset
- Customer segmentation by contract type

### 3. Analytics
- Revenue by region and industry
- Top products by revenue
- Churn distribution by Internet Service type

### 4. Revenue Intelligence
- Top-performing subregions
- Product performance ranking
- Historical trends and seasonal patterns

### 5. Churn Prediction
- Churn rate by contract type
- High-risk customer segments
- Risk visualization by Internet Service

### 6. Forecasting
- 6-month revenue projection
- Linear regression model with historical data
- Forecast accuracy score

### 7. Reports
- Executive summary comparison
- SaaS vs Telco dataset feature matrix
- Recommendations for platform usage

## Deployment to Render

### 1. Push to GitHub
```bash
git add .
git commit -m "Initial commit"
git push origin main
```

### 2. Connect to Render
1. Go to [render.com](https://render.com)
2. Click **New +** → **Web Service**
3. Connect your GitHub repository
4. Select the repository and branch
5. Set environment variables:
   - `DATABASE_URL` — PostgreSQL URL
   - `GOOGLE_CLIENT_ID`
   - `GOOGLE_CLIENT_SECRET`
   - `OAUTH_REDIRECT_URI` — Your Render URL
   - `SMTP_*` — Email credentials

### 3. Deploy
- Render automatically deploys from `render.yaml`
- App runs at `https://your-app-name.onrender.com`

## Environment Variables

| Variable | Required | Example |
|----------|----------|---------|
| `DATABASE_URL` | Yes | `sqlite:///./saas_analytics.db` or PostgreSQL URL |
| `GOOGLE_CLIENT_ID` | For OAuth | `xxx.apps.googleusercontent.com` |
| `GOOGLE_CLIENT_SECRET` | For OAuth | `GOCSPX-xxx` |
| `OAUTH_REDIRECT_URI` | For OAuth | `http://localhost:8501` |
| `SMTP_SERVER` | For email | `smtp.gmail.com` |
| `SMTP_PORT` | For email | `587` |
| `SMTP_EMAIL` | For email | `your_email@gmail.com` |
| `SMTP_PASSWORD` | For email | App password (not account password) |

## Data Sources

### AWS SaaS Sales Dataset
- 9,994 records
- Columns: Region, Subregion, Industry, Product, Sales, Profit, Discount, Quantity
- Time period: 2022-2023
- Use for: Revenue analytics, forecasting, customer insights

### IBM Telco Customer Churn Dataset
- 7,043 customer records
- Columns: Customer ID, Tenure, Contract Type, Internet Service, Churn
- Attributes: Monthly Charges, Total Charges, Demographics
- Use for: Churn prediction, retention analysis, risk segmentation

## API Endpoints (Future)

Future FastAPI implementation will expose:
- `/api/analytics/revenue` — Revenue metrics
- `/api/analytics/churn` — Churn rates
- `/api/predict/churn` — Churn predictions
- `/api/forecast/revenue` — Revenue forecast

## Machine Learning Models

### Churn Prediction
- **Algorithm:** RandomForestClassifier
- **Target:** Binary classification (Churn: Yes/No)
- **Features:** Contract type, tenure, charges, services
- **Accuracy:** ~79% (on Telco dataset)

### Revenue Forecasting
- **Algorithm:** LinearRegression
- **Target:** Monthly revenue projection
- **Periods:** 6 months ahead
- **Features:** Historical monthly sales

## Testing

To validate the app locally:

```bash
# 1. Create a test account
streamlit run app.py
# Sign up with email/password

# 2. Test Google OAuth
# Click "Continue with Google" (requires credentials)

# 3. View all dashboard pages
# Navigate through sidebar: Dashboard → Analytics → Revenue → Churn → Forecast → Reports

# 4. Check email integration (optional)
# Configure SMTP in .env and trigger alerts
```

## Contributing

1. Create a feature branch: `git checkout -b feature/your-feature`
2. Commit your changes: `git commit -am 'Add feature'`
3. Push to branch: `git push origin feature/your-feature`
4. Submit a pull request

## Security

- ✅ Passwords hashed with bcrypt
- ✅ Google OAuth state validation
- ✅ SQL injection prevention (SQLAlchemy)
- ✅ CSRF protection on forms
- ✅ Environment variables for secrets
- ✅ `.gitignore` excludes `.env` and credentials

## License

MIT License — See LICENSE file

## Support

- **Documentation:** See docstrings in code
- **Issues:** GitHub Issues
- **Email:** your-email@example.com

## Changelog

### v1.0.0 (2026-06-01)
- Initial release
- Google OAuth integration
- SaaS + Telco dataset analytics
- Churn prediction & revenue forecasting
- Professional dark theme
- Email notifications
- PDF report generation

---

**Built with ❤️ for SaaS businesses**
