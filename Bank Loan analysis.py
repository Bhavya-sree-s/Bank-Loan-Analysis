#!/usr/bin/env python
# coding: utf-8

# In[75]:


# -------------------------
# 📊 Bank Loan Analysis
# -------------------------
import pandas as pd

# Load dataset
df = pd.read_csv("Bank_Loan_Analysis.csv.csv")  

# Convert dates
df['issue_date'] = pd.to_datetime(df['issue_date'], errors='coerce', dayfirst=True)

def fmt_money(n):
    if n >= 1e9: return f"${n/1e9:.1f}B"
    if n >= 1e6: return f"${n/1e6:.1f}M"
    if n >= 1e3: return f"${n/1e3:.1f}K"
    return f"${n:,.0f}"

def fmt_number(n):
    if n >= 1e6: return f"{n/1e6:.1f}M"
    if n >= 1e3: return f"{n/1e3:.1f}K"
    return str(n)

def fmt_pct(p): return f"{p:.2f}%"

# -------------------------
# A. BANK LOAN REPORT | SUMMARY
# -------------------------

# Total Loan Applications
total_apps = df['id'].count()

# MTD (December) & PMTD (November) Applications
mtd_apps = df[df['issue_date'].dt.month == 12]['id'].count()
pmtd_apps = df[df['issue_date'].dt.month == 11]['id'].count()

# Total Funded Amount
total_funded = df['loan_amount'].sum()
mtd_funded = df[df['issue_date'].dt.month == 12]['loan_amount'].sum()
pmtd_funded = df[df['issue_date'].dt.month == 11]['loan_amount'].sum()

# Total Amount Received
total_received = df['total_payment'].sum()
mtd_received = df[df['issue_date'].dt.month == 12]['total_payment'].sum()
pmtd_received = df[df['issue_date'].dt.month == 11]['total_payment'].sum()

# Avg Interest & DTI
avg_int_rate = df['int_rate'].mean() * 100
mtd_avg_int = df[df['issue_date'].dt.month == 12]['int_rate'].mean() * 100
pmtd_avg_int = df[df['issue_date'].dt.month == 11]['int_rate'].mean() * 100

avg_dti = df['dti'].mean() * 100
mtd_avg_dti = df[df['issue_date'].dt.month == 12]['dti'].mean() * 100
pmtd_avg_dti = df[df['issue_date'].dt.month == 11]['dti'].mean() * 100

# Good Loans
good_loans = df[df['loan_status'].isin(['Fully Paid','Current'])]
good_apps = good_loans['id'].count()
good_funded = good_loans['loan_amount'].sum()
good_received = good_loans['total_payment'].sum()
good_pct = (good_apps / total_apps) * 100

# Bad Loans
bad_loans = df[df['loan_status'] == 'Charged Off']
bad_apps = bad_loans['id'].count()
bad_funded = bad_loans['loan_amount'].sum()
bad_received = bad_loans['total_payment'].sum()
bad_pct = (bad_apps / total_apps) * 100

# Loan Status Breakdown
loan_status_summary = df.groupby("loan_status").agg(
    LoanCount=("id","count"),
    Total_Amount_Received=("total_payment","sum"),
    Total_Funded_Amount=("loan_amount","sum"),
    Interest_Rate=("int_rate", lambda x: x.mean()*100),
    DTI=("dti", lambda x: x.mean()*100)
)

# -------------------------
# PRINT RESULTS
# -------------------------
print("\n===== KPI SUMMARY =====")
print("Total Applications:", fmt_number(total_apps))
print("MTD Applications:", fmt_number(mtd_apps), "| PMTD:", fmt_number(pmtd_apps))
print("Total Funded Amount:", fmt_money(total_funded), "| MTD:", fmt_money(mtd_funded), "| PMTD:", fmt_money(pmtd_funded))
print("Total Received:", fmt_money(total_received), "| MTD:", fmt_money(mtd_received), "| PMTD:", fmt_money(pmtd_received))
print("Average Interest Rate:", fmt_pct(avg_int_rate), "| MTD:", fmt_pct(mtd_avg_int), "| PMTD:", fmt_pct(pmtd_avg_int))
print("Average DTI:", fmt_pct(avg_dti), "| MTD:", fmt_pct(mtd_avg_dti), "| PMTD:", fmt_pct(pmtd_avg_dti))

print("\n===== GOOD LOANS =====")
print("Applications:", fmt_number(good_apps), "| %:", fmt_pct(good_pct))
print("Funded Amount:", fmt_money(good_funded))
print("Received Amount:", fmt_money(good_received))

print("\n===== BAD LOANS =====")
print("Applications:", fmt_number(bad_apps), "| %:", fmt_pct(bad_pct))
print("Funded Amount:", fmt_money(bad_funded))
print("Received Amount:", fmt_money(bad_received))

print("\n===== LOAN STATUS SUMMARY =====")
print(loan_status_summary)

print("\n===== MONTHLY SUMMARY =====")
print(df.groupby(df['issue_date'].dt.month_name()).agg(
    Total_Loan_Applications=("id","count"),
    Total_Funded_Amount=("loan_amount","sum"),
    Total_Amount_Received=("total_payment","sum")
))

print("\n===== STATE SUMMARY (Top 5) =====")
print(df.groupby("address_state").agg(
    Total_Loan_Applications=("id","count"),
    Total_Funded_Amount=("loan_amount","sum"),
    Total_Amount_Received=("total_payment","sum")
).sort_values("Total_Loan_Applications", ascending=False).head())

print("\n===== TERM SUMMARY =====")
print(term_summary)

print("\n===== EMPLOYEE LENGTH SUMMARY =====")
print(emp_summary)

print("\n===== PURPOSE SUMMARY (Top 5) =====")
print(purpose_summary.head())

print("\n===== HOME OWNERSHIP SUMMARY =====")
print(home_summary)

print("\n===== GRADE A PURPOSE SUMMARY =====")
print(gradeA_summary)


# In[76]:


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# Convert issue_date to datetime
df['issue_date'] = pd.to_datetime(df['issue_date'], errors='coerce', dayfirst=True)
df['Month'] = df['issue_date'].dt.month_name()

# -------------------------
# 📊 KPI SUMMARY
# -------------------------
print("===== SUMMARY KPIs =====")
print("Total Applications:", df['id'].count())
print("Total Funded Amount:", df['loan_amount'].sum())
print("Total Amount Received:", df['total_payment'].sum())
print("Average Interest Rate:", round(df['int_rate'].mean() * 100, 2), "%")
print("Average DTI:", round(df['dti'].mean() * 100, 2), "%")

# -------------------------
# 📊 Good vs Bad Loan 
# -------------------------

# --- metrics ---
total_apps = int(df['id'].count())
good_mask = df['loan_status'].isin(['Fully Paid','Current'])
bad_mask  = df['loan_status'] == 'Charged Off'

good_apps = int(good_mask.sum())
bad_apps  = int(bad_mask.sum())

good_funded = df.loc[good_mask, 'loan_amount'].sum()
bad_funded  = df.loc[bad_mask,  'loan_amount'].sum()

good_recv = df.loc[good_mask, 'total_payment'].sum()
bad_recv  = df.loc[bad_mask,  'total_payment'].sum()

good_pct = good_apps / total_apps if total_apps else 0
bad_pct  = bad_apps  / total_apps if total_apps else 0

# --- formatters ---
def fmt_count_k(n): return f"{n/1000:.0f}K" if n >= 1000 else str(n)
def fmt_money_m(n): return f"${n/1e6:,.1f}M"
def fmt_pct(p): return f"{p*100:.1f}%"

# --- plotting ---
fig, axes = plt.subplots(1, 2, figsize=(12,6))

# GOOD LOANS
sizes = [good_apps, total_apps-good_apps]
axes[0].pie(sizes, colors=["#5bc0ff", "#133a5a"], startangle=90,
            wedgeprops=dict(width=0.3, edgecolor="white"))
axes[0].text(0, 0, fmt_pct(good_pct), ha="center", va="center",
             fontsize=16, color="#ffd966", fontweight="bold")

# KPI text 
axes[0].text(1.2, 0.5, "Good Loan Applications", fontsize=10, color="black")
axes[0].text(1.2, 0.35, fmt_count_k(good_apps), fontsize=16, color="#ffd966", fontweight="bold")

axes[0].text(1.2, 0.15, "Good Loan Funded Amount", fontsize=10, color="black")
axes[0].text(1.2, 0.02, fmt_money_m(good_funded), fontsize=12, color="#ffd966", fontweight="bold")

axes[0].text(1.2, -0.18, "Good Loan Received Amount", fontsize=10, color="black")
axes[0].text(1.2, -0.31, fmt_money_m(good_recv), fontsize=12, color="#ffd966", fontweight="bold")

axes[0].set_title("GOOD LOAN ISSUED", fontsize=12, fontweight="bold")

# BAD LOANS
sizes2 = [bad_apps, total_apps-bad_apps]
axes[1].pie(sizes2, colors=["#ff8a66", "#133a5a"], startangle=90,
            wedgeprops=dict(width=0.3, edgecolor="white"))
axes[1].text(0, 0, fmt_pct(bad_pct), ha="center", va="center",
             fontsize=16, color="#ff6f61", fontweight="bold")

# KPI text 
axes[1].text(1.2, 0.5, "Bad Loan Applications", fontsize=10, color="black")
axes[1].text(1.2, 0.35, fmt_count_k(bad_apps), fontsize=16, color="#ff6f61", fontweight="bold")

axes[1].text(1.2, 0.15, "Bad Loan Funded Amount", fontsize=10, color="black")
axes[1].text(1.2, 0.02, fmt_money_m(bad_funded), fontsize=12, color="#ff6f61", fontweight="bold")

axes[1].text(1.2, -0.18, "Bad Loan Received Amount", fontsize=10, color="black")
axes[1].text(1.2, -0.31, fmt_money_m(bad_recv), fontsize=12, color="#ff6f61", fontweight="bold")

axes[1].set_title("BAD LOAN ISSUED", fontsize=12, fontweight="bold")

for ax in axes:
    ax.set(aspect="equal")
    ax.axis("off")

plt.tight_layout()
plt.show()

# -------------------------
# 📊 Loan Status Distribution
# -------------------------
plt.figure(figsize=(8,5))
sns.countplot(data=df, x="loan_status", order=df['loan_status'].value_counts().index, palette="Set2")
plt.title("Loan Status Distribution")
plt.ylabel("Number of Loans")
plt.xlabel("Loan Status")
plt.xticks(rotation=30)
plt.show()


# -------------------------
# 📊 Loan Applications by Month 
# -------------------------
month_order = ["January","February","March","April","May","June",
               "July","August","September","October","November","December"]

monthly_summary = monthly_summary.set_index("Month_Name").loc[month_order].reset_index()

# Plot line chart
plt.figure(figsize=(10,6))
plt.plot(monthly_summary["Month_Name"], monthly_summary["Total_Amount_Received"],
         marker='o', color="blue", linewidth=2)

# Add value labels with millions formatting
for i, v in enumerate(monthly_summary["Total_Amount_Received"]):
    plt.text(i, v + (monthly_summary["Total_Amount_Received"].max()*0.01),
             f"${v/1e6:.1f}M", ha="center", fontsize=9, color="black")

# Title & labels
plt.title("Total Amount Received by Month", fontsize=14, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Total Amount Received ($)")
plt.xticks(rotation=45)
plt.grid(True, linestyle="--", alpha=0.6)

plt.tight_layout()
plt.show()

# -------------------------
# 📊 Top 10 States by Applications
# -------------------------
top_states = df['address_state'].value_counts().head(10).index
plt.figure(figsize=(10,5))
sns.countplot(data=df[df['address_state'].isin(top_states)], 
              x="address_state", order=top_states, palette="coolwarm")
plt.title("Top 10 States by Loan Applications")
plt.ylabel("Number of Applications")
plt.xlabel("State")
plt.show()

# -------------------------
# 📊 Loans by Term
# -------------------------

# Data
labels = term_summary["term"]
sizes = term_summary["Total_Amount_Received"]

# Convert to Millions for readability
sizes_m = sizes / 1e6  

# Colors
colors = ["#5bc0ff", "#ff6f61"]

# Plot
plt.figure(figsize=(6,6))
wedges, texts, autotexts = plt.pie(
    sizes, labels=labels, startangle=90,
    colors=colors, textprops={"fontsize":12},
    autopct=lambda p: f"${p*sum(sizes)/100/1e6:.1f}M\n({p:.1f}%)"
)

# Make it a doughnut
centre_circle = plt.Circle((0,0), 0.70, fc='white')
fig = plt.gcf()
fig.gca().add_artist(centre_circle)

# Title
plt.title("Total Amount Received by Loan Term", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.show()

# -------------------------
# 📊 Total Loan Received by Employee Length
# -------------------------
# Group by emp_length and sum total_payment
emp_loan = df.groupby("emp_length")["total_payment"].sum().reset_index()

# Sort descending
emp_loan = emp_loan.sort_values(by="total_payment", ascending=False)

# Convert values to Millions
emp_loan["total_payment_m"] = emp_loan["total_payment"] / 1e6

# Plot (using a single color instead of palette error)
plt.figure(figsize=(8,5))
bars = sns.barplot(data=emp_loan, 
                   y="emp_length", 
                   x="total_payment_m", 
                   color="coral",   # ✅ fixed here
                   orient="h")

# Title & labels
plt.title("Total Loan Received by Employee Length", fontsize=13, fontweight="bold")
plt.xlabel("Total Received (Million $)")
plt.ylabel("Employee Length")

# Annotate values at the end of each bar
for i, v in enumerate(emp_loan["total_payment_m"]):
    plt.text(v + 2, i, f"${v:.0f}M", color="black", va="center", fontweight="bold")

plt.show()

# -------------------------
# 📊 Loans by Purpose 
# -------------------------
plt.figure(figsize=(10,6))
sns.countplot(data=df, 
              y="purpose", 
              order=df['purpose'].value_counts().index, 
              palette="Spectral",
              orient="h")

plt.title("Loan Applications by Purpose", fontsize=13, fontweight="bold")
plt.xlabel("Number of Applications")
plt.ylabel("Purpose")
plt.show()

# -------------------------
# 📊 Loans by Home Ownership
# -------------------------

fig = px.treemap(
    term_summary,
    path=['term'],  # hierarchy (only one level here)
    values='Total_Amount_Received',
    color='Total_Amount_Received',
    color_continuous_scale='Blues'
)

fig.update_layout(title="Total Amount Received by Loan Term (Treemap)")
fig.show()




# In[ ]:




