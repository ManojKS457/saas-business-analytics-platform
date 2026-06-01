import pandas as pd
from datetime import datetime
from services.data_service import saas_summary, churn_summary


def generate_executive_summary():
    saas = saas_summary()
    churn = churn_summary()
    
    return {
        "report_date": datetime.now().strftime("%Y-%m-%d"),
        "total_revenue": saas["total_revenue"],
        "total_profit": saas["total_profit"],
        "total_customers": saas["total_customers"],
        "churn_rate": churn["churn_rate"],
        "active_customers": churn["active_customers"]
    }


def generate_pdf_report():
    from reportlab.lib.pagesizes import letter
    from reportlab.pdfgen import canvas
    
    summary = generate_executive_summary()
    filename = f"reports/pdf/Executive_Report_{summary['report_date']}.pdf"
    
    c = canvas.Canvas(filename, pagesize=letter)
    c.drawString(50, 750, "SaaS Business Analytics Executive Report")
    c.drawString(50, 720, f"Report Date: {summary['report_date']}")
    c.drawString(50, 690, f"Total Revenue: ${summary['total_revenue']:,.2f}")
    c.drawString(50, 660, f"Churn Rate: {summary['churn_rate']:.2f}%")
    c.save()
    
    return filename
