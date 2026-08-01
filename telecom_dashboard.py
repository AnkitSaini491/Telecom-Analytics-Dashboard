import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# TELECOM ANALYTICS DATA
# ==========================================

telecom = {

    "Month":[
        "Jan","Feb","Mar","Apr","May","Jun",
        "Jul","Aug","Sep","Oct","Nov","Dec"
    ],

    "Subscribers":[
        15000,15400,15850,16320,16800,17350,
        17900,18500,19150,19800,20500,21300
    ],

    "Active_Users":[
        14200,14580,14990,15420,15860,16340,
        16890,17420,18010,18620,19350,20100
    ],

    "Revenue":[
        120000,124000,129000,134000,139000,145000,
        151000,157000,164000,171000,179000,188000
    ],

    "Call_Success":[
        97.2,97.4,97.6,97.8,98.0,98.1,
        98.2,98.3,98.4,98.5,98.6,98.8
    ],

    "Data_Usage":[
        820,860,900,940,980,1030,
        1080,1140,1200,1270,1340,1420
    ]
}

df = pd.DataFrame(telecom)

# ==========================================
# KPI VALUES
# ==========================================

total_subscribers = df["Subscribers"].sum()
active_users = df["Active_Users"].sum()
avg_call_success = df["Call_Success"].mean()
total_revenue = df["Revenue"].sum()
total_data = df["Data_Usage"].sum()
network_coverage = 99.2

# ==========================================
# DASHBOARD STYLE
# ==========================================

plt.style.use("dark_background")

fig = plt.figure(figsize=(20,12))
fig.patch.set_facecolor("#0B1220")

fig.suptitle(
    "TELECOM ANALYTICS DASHBOARD",
    fontsize=28,
    color="white",
    fontweight="bold"
)

# ==========================================
# KPI CARDS
# ==========================================

plt.figtext(
0.02,0.90,
f"Subscribers\n{total_subscribers:,}",
fontsize=14,
bbox=dict(facecolor="#2563EB", boxstyle="round,pad=0.8")
)

plt.figtext(
0.18,0.90,
f"Active Users\n{active_users:,}",
fontsize=14,
bbox=dict(facecolor="#16A34A", boxstyle="round,pad=0.8")
)

plt.figtext(
0.36,0.90,
f"Revenue\n₹{total_revenue:,.0f}",
fontsize=14,
bbox=dict(facecolor="#F59E0B", boxstyle="round,pad=0.8")
)

plt.figtext(
0.54,0.90,
f"Call Success\n{avg_call_success:.1f}%",
fontsize=14,
bbox=dict(facecolor="#DC2626", boxstyle="round,pad=0.8")
)

plt.figtext(
0.72,0.90,
f"Data Usage\n{total_data:,} TB",
fontsize=14,
bbox=dict(facecolor="#8B5CF6", boxstyle="round,pad=0.8")
)

plt.figtext(
0.88,0.90,
f"Coverage\n{network_coverage:.1f}%",
fontsize=14,
bbox=dict(facecolor="#06B6D4", boxstyle="round,pad=0.8")
)

# ==========================================
# CHART 1 - MONTHLY SUBSCRIBER GROWTH
# ==========================================

ax1 = plt.subplot(3,2,1)

ax1.plot(
    df["Month"],
    df["Subscribers"],
    marker="o",
    linewidth=3,
    color="cyan"
)

ax1.fill_between(
    df["Month"],
    df["Subscribers"],
    color="cyan",
    alpha=0.30
)

ax1.set_title("Monthly Subscriber Growth")
ax1.set_xlabel("Month")
ax1.set_ylabel("Subscribers")
ax1.grid(alpha=0.3)
ax1.tick_params(axis="x", rotation=45)

# ==========================================
# CHART 2 - MONTHLY REVENUE TREND
# ==========================================

ax2 = plt.subplot(3,2,2)

ax2.plot(
    df["Month"],
    df["Revenue"],
    marker="o",
    linewidth=3,
    color="gold"
)

ax2.fill_between(
    df["Month"],
    df["Revenue"],
    color="gold",
    alpha=0.30
)

ax2.set_title("Monthly Revenue Trend")
ax2.set_ylabel("Revenue (₹)")
ax2.grid(alpha=0.3)
ax2.tick_params(axis="x", rotation=45)


# ==========================================
# CHART 3 - CALL TRAFFIC ANALYSIS
# ==========================================

call_traffic = pd.DataFrame({

    "Month":[
        "Jan","Feb","Mar","Apr","May","Jun",
        "Jul","Aug","Sep","Oct","Nov","Dec"
    ],

    "Calls(Million)":[
        12.5,12.9,13.4,13.9,14.5,15.2,
        15.8,16.4,17.0,17.7,18.5,19.3
    ]
})

ax3 = plt.subplot(3,2,3)

ax3.plot(
    call_traffic["Month"],
    call_traffic["Calls(Million)"],
    marker="o",
    linewidth=3,
    color="lime"
)

ax3.fill_between(
    call_traffic["Month"],
    call_traffic["Calls(Million)"],
    color="lime",
    alpha=0.30
)

ax3.set_title("Monthly Call Traffic")
ax3.set_ylabel("Calls (Million)")
ax3.grid(alpha=0.3)
ax3.tick_params(axis="x", rotation=45)


# ==========================================
# CHART 4 - DATA USAGE TREND
# ==========================================

ax4 = plt.subplot(3,2,4)

ax4.bar(
    df["Month"],
    df["Data_Usage"],
    color="deepskyblue"
)

ax4.set_title("Monthly Data Usage")
ax4.set_ylabel("Usage (TB)")
ax4.grid(alpha=0.3)
ax4.tick_params(axis="x", rotation=45)


# ==========================================
# CHART 5 - REGION-WISE SUBSCRIBERS
# ==========================================

region = pd.DataFrame({

    "Region":[
        "North",
        "South",
        "East",
        "West",
        "Central"
    ],

    "Subscribers":[
        5200,
        4700,
        4300,
        3900,
        3600
    ]
})

ax5 = plt.subplot(3,2,5)

ax5.bar(
    region["Region"],
    region["Subscribers"],
    color="orange"
)

ax5.set_title("Region-wise Subscribers")
ax5.set_ylabel("Subscribers")
ax5.grid(alpha=0.3)


# ==========================================
# CHART 6 - NETWORK PERFORMANCE
# ==========================================

network = pd.DataFrame({

    "Technology":[
        "2G",
        "3G",
        "4G",
        "5G"
    ],

    "Availability":[
        92,
        95,
        98,
        99
    ]
})

ax6 = plt.subplot(3,2,6)

ax6.bar(
    network["Technology"],
    network["Availability"],
    color=[
        "#EF4444",
        "#F59E0B",
        "#10B981",
        "#3B82F6"
    ]
)

ax6.set_title("Network Availability")
ax6.set_ylabel("Availability (%)")
ax6.set_ylim(80,100)
ax6.grid(alpha=0.3)

plt.tight_layout(rect=[0,0,1,0.88])
# ==========================================
# CHART 7 - RECHARGE PLAN DISTRIBUTION
# ==========================================

plans = pd.DataFrame({

    "Plan":[
        "Basic",
        "Standard",
        "Premium",
        "Unlimited"
    ],

    "Users":[
        4200,
        6500,
        5100,
        5500
    ]
})

plt.figure(figsize=(8,6))
plt.style.use("dark_background")

plt.pie(
    plans["Users"],
    labels=plans["Plan"],
    autopct="%1.1f%%",
    startangle=90,
    colors=["#3B82F6","#10B981","#F59E0B","#EF4444"]
)

plt.title("Recharge Plan Distribution")

plt.tight_layout()
plt.show()


# ==========================================
# CHART 8 - 4G VS 5G USERS
# ==========================================

technology = pd.DataFrame({

    "Technology":[
        "4G",
        "5G"
    ],

    "Users":[
        13200,
        8100
    ]
})

plt.figure(figsize=(8,5))
plt.style.use("dark_background")

plt.bar(
    technology["Technology"],
    technology["Users"],
    color=["dodgerblue","limegreen"]
)

plt.title("4G vs 5G Users")
plt.ylabel("Subscribers")
plt.grid(alpha=0.3)

plt.tight_layout()
plt.show()


# ==========================================
# CHART 9 - CUSTOMER CHURN ANALYSIS
# ==========================================

churn = pd.DataFrame({

    "Status":[
        "Active",
        "Churned"
    ],

    "Customers":[
        20100,
        1200
    ]
})

plt.figure(figsize=(8,5))
plt.style.use("dark_background")

plt.bar(
    churn["Status"],
    churn["Customers"],
    color=["green","red"]
)

plt.title("Customer Churn Analysis")
plt.ylabel("Customers")
plt.grid(alpha=0.3)

plt.tight_layout()
plt.show()


# ==========================================
# CHART 10 - MONTHLY CALL SUCCESS RATE
# ==========================================

plt.figure(figsize=(10,5))
plt.style.use("dark_background")

plt.plot(
    df["Month"],
    df["Call_Success"],
    marker="o",
    linewidth=3,
    color="cyan"
)

plt.fill_between(
    df["Month"],
    df["Call_Success"],
    color="cyan",
    alpha=0.30
)

plt.title("Monthly Call Success Rate")
plt.ylabel("Success Rate (%)")
plt.grid(alpha=0.3)

plt.tight_layout()
plt.show()


# ==========================================
# SUMMARY REPORT
# ==========================================

best_month = df.loc[df["Revenue"].idxmax()]

print("="*65)
print("TELECOM ANALYTICS SUMMARY")
print("="*65)

print(f"Total Subscribers     : {total_subscribers:,}")
print(f"Active Users          : {active_users:,}")
print(f"Total Revenue         : ₹{total_revenue:,.0f}")
print(f"Average Call Success  : {avg_call_success:.2f}%")
print(f"Total Data Usage      : {total_data:,} TB")
print(f"Network Coverage      : {network_coverage:.1f}%")

print(f"\nHighest Revenue Month : {best_month['Month']}")
print(f"Revenue               : ₹{best_month['Revenue']:,}")

print("="*65)


# ==========================================
# SAVE DASHBOARD
# ==========================================

fig.savefig(
    "telecom_dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

print("\nDashboard saved as telecom_dashboard.png")


# ==========================================
# PROJECT DETAILS
# ==========================================

print("\nProject Name : Telecom Analytics Dashboard")
print("Technology   : Python | Pandas | Matplotlib")
print("Domain       : Telecom Analytics")
print("Status       : Dashboard Generated Successfully")


# ==========================================
# FOOTER
# ==========================================

plt.figtext(
    0.27,
    0.02,
    "Developed using Python | Pandas | Matplotlib",
    fontsize=11,
    color="white"
)

plt.show()

