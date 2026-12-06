#Self Assesment Questions
#1. Yes, each of the charts created have a clear title,
#labeled axis and are displayed in a essay chart to read.
#
#2. Exercise 1, South generated $605,454.95 in revenue, making it
#28.61% above the average revenue per region. Exercise 2, December has
#the highest revenue at $199,684.11 which is 26.48% above the monthly average.
#Exercise 3, Mean order revenue is $409.32, while median is $144.99 &
#the distribution right skewed.
#
#3. I had difficult understanding like specific stuff in building the charts like plt.tight_layout()
#, the ticks one pit.figure. But I think I understand it know as I got AI to explain it to me.

#Imported packages
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# Exercise 1 - Revenue by Region
# ==========================================
print('--Exercise 1--')
df = pd.read_csv("data/clean_sales.csv")
region_revenue = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
)
region_revenue = region_revenue.sort_values(
    by="revenue", ascending=False
)
plt.figure(figsize=(10, 5))
plt.bar(region_revenue["region"], region_revenue["revenue"])
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()
print(region_revenue)
#Top region is the South, making the highest revenue
#of $605,454.95.

# ==========================================
# Exercise 2 - Monthly Revenue Trend
# ==========================================
print('--Exercise 2--')
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month
monthly_revenue = (
    df.groupby("month")["revenue"]
    .sum()
    .reset_index()
)
plt.figure(figsize=(10, 5))
plt.plot(
    monthly_revenue["month"],
    monthly_revenue["revenue"],
    marker="o"
)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.show()
print(monthly_revenue)
#December has the highest revenue at $199,684.11, which puts it
#26.48% above the monthly average.

# ==========================================
# Exercise 3 - Order Size Distribution
# ==========================================
print('--Exercise 3--')
plt.figure(figsize=(10, 5))
plt.hist(df["revenue"], bins=20)
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.show()
print("Mean Order Size:", df["revenue"].mean())
print("Median Order Size:", df["revenue"].median())
#The order revenue is seen to be right skewed, this means that
#small numbers of high value orders affect the mean by raising it. 
#Therefore the median $144.99 can be seen to represent a typical order.

# ==========================================
# Exercise 4 - Custom Business Question
# ==========================================
print("--Exercise 4--")
#Which region has the highest average order revenue?
#A bar chart is the best to display this data because,
#it allows to eassily see the regions side by sides of there
#average revenues.
average_revenue = (
    df.groupby("region")["revenue"]
    .mean()
    .reset_index()
)
average_revenue = average_revenue.sort_values(
    by="revenue", ascending=False
)
plt.figure(figsize=(10, 5))
plt.bar(
    average_revenue["region"],
    average_revenue["revenue"],
    color="steelblue"
)
plt.title("Average Order Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Average Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.show()
print(average_revenue)
#The North has the highest average order revenue, being $454.00
#per order.

# ==========================================
# Exercise 5 - Seaborn Chart
# ==========================================
print('--Exercise 5--')
plt.figure(figsize=(10, 5))
sns.barplot(
    data=region_revenue,
    x="region",
    y="revenue",
    color="steelblue"
)
plt.title("Total Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region_seaborn.png", dpi=150)
plt.show()
#Seaborn is able to automatically calculate the bar heights plus
#consistant plotting style, while Matplotlib requires requires
#you to specifiy the bars.

# ==========================================
# Exercise 6 - Regional Revenue and Order Counts
# ==========================================
print('--Exercise 6--')
regional_summary = (
    df.groupby("region")
    .agg(
        total_revenue=("revenue", "sum"),
        order_count=("revenue", "count")
    )
    .reset_index()
)
print(regional_summary)
#South has the most orders being 1,465, while the North
#has the highest average order value at $454.00.
