from data_loader import load_and_clean
from analyzer import analyze
import matplotlib.pyplot as plt
import seaborn as sns
import os


def chart_generator(by_salesperson, by_product, by_region, daily):
    # Create charts folder if it doesn't exist
    os.makedirs("charts", exist_ok=True)


    # Set the visual style
    sns.set_theme(style="whitegrid")

    #CHART BY Revenue by saleperson
    plt.figure(figsize=(8, 5))
    plt.bar(by_salesperson.index,by_salesperson.values,color="steelblue")
    plt.title("REVENUE BY SALESPERSON")
    plt.xlabel("Salesperson")
    plt.ylabel(" Revenue in rupees")
    plt.tight_layout()
    plt.savefig("charts/salesperson revenue.png")
    plt.close()
    print("chart 1 saved ")

    #CHART BY Revenue by product
    plt.figure(figsize=(8, 5))
    plt.bar(by_product.index,by_product.values,color="coral")
    plt.title("REVENUE BY PRODUCT")
    plt.xlabel("Products")
    plt.ylabel("Revenu in rupees")
    plt.tight_layout()
    plt.savefig("charts/byproduct revenue.png")
    plt.close()
    print("chart 2 saved")

    #CHART DAILY REVENUE TREND

    plt.figure(figsize=(10, 5))
    plt.plot(daily.index, daily.values, marker="o", color="green", linewidth=2)
    plt.title("Daily Revenue Trend")
    plt.xlabel("Date")
    plt.ylabel("Revenue in rupees")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("charts/daily_trend.png")
    plt.close()
    print("Chart 3 saved")

    # CHART Revenue by Region
    plt.figure(figsize=(6, 6))
    plt.pie(by_region.values, labels=by_region.index, autopct="%1.1f%%", startangle=90)
    plt.title("Revenue by Region")
    plt.tight_layout()
    plt.savefig("charts/region_revenue.png")
    plt.close()
    print("Chart 4 saved.")

    print("\nAll charts saved in /charts folder.")

df = load_and_clean()
by_salesperson, by_product, by_region, daily = analyze(df)
chart_generator(by_salesperson, by_product, by_region, daily)





