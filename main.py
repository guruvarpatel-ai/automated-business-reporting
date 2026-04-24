from data_loader import load_and_clean
from analyzer import analyze
from chart_generator import  chart_generator
from report import build_report
from email_sender import send_report

def main():
    print("Starting Automated Report System...\n")

    # Step 1 - Load and clean
    df = load_and_clean()

    # Step 2 - Analyze
    by_salesperson, by_product, by_region, daily = analyze(df)

    # Step 3 - Generate charts
    chart_generator(by_salesperson, by_product, by_region, daily)

    # Step 4 - Build report
    report_file = build_report(df, by_salesperson, by_product, by_region, daily)

    # Step 5 - Send email
    send_report(report_file)

    print("\nAll Done! Report delivered successfully.")

main()