from datetime import datetime
from data_loader import load_and_clean
from analyzer import analyze
import os


def build_report(df, by_salesperson, by_product, by_region, daily):
    os.makedirs("reports", exist_ok=True)

    totalrevenue=df['revenue'].sum()
    top_performer=by_salesperson.index[0]
    top_performer_revenue = by_salesperson.values[0]
    best_product = by_product.index[0]
    best_product_revenue = by_product.values[0]
    best_region = by_region.index[0]
    best_day=daily.idxmax()
    worst_day=daily.idxmin()
    best_day_revenue = daily.max()
    worst_day_revenue = daily.min()
    today = datetime.now().strftime("%d-%b-%Y")

    #BUILD REPORT
    report=f"""
    ====================================
       AUTOMATED REPORT GENEARTOR
       Generated: {today}
    ====================================
    
    TOTAL REVENUE: Rs.{totalrevenue:,}
    TOP PERFORMER : {top_performer} (Rs.{top_performer_revenue:,})
    BEST PRODUCT  : {best_product} (Rs.{best_product_revenue:,})
    BEST REGION   : {best_region}
    
    DAILY HIGHLIGHTS:
    Best Day  : {best_day}  Rs.{best_day_revenue:,}
    Worst Day : {worst_day}  Rs.{worst_day_revenue:,}
    
    ====================================
       REPORT GENERATE AUTOMATICALLY 
    ====================================
"""
    #save this file
    filename = f"reports/report.txt"
    with open(filename,"w") as f:
        f.write(report)
        print(report)
        print("Report saved as report.txt")

        return filename

df = load_and_clean()
by_salesperson, by_product, by_region, daily = analyze(df)
build_report(df, by_salesperson, by_product, by_region, daily)



