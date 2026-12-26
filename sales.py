# %% [markdown]
# # New Year Sales Analysis
# Exploring customer behaviour with pandas, matplotlib and seaborn.

# %% [markdown]
# ## Step 1: Import libraries

# %%
# %matplotlib inline  (only needed in a notebook)
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
sns.set_theme(style="whitegrid")

def label(ax, fmt="%.0f"):
    for bars in ax.containers:
        ax.bar_label(bars, fmt=fmt, fontsize=8, padding=2)

# %% [markdown]
# ## Step 2: Load and explore

# %%
df = pd.read_csv("D:\\Downloads\\New Year Sales Data.csv", encoding="unicode_escape")
print(df.shape)
print(df.head())

# %% [markdown]
# ## Step 3: Data cleaning

# %%
print(df.isnull().sum())
df = df.drop(columns=["Status", "unnamed1"]).dropna()
df["Amount"] = df["Amount"].astype(int)
print("Shape after cleaning:", df.shape)

# %% [markdown]
# ## Step 4: Summary

# %%
print(df.describe())

# %%
print(df.nunique())

# %% [markdown]
# ## 1. Gender: who has higher purchasing power?

# %%
total = df.groupby("Gender")["Amount"].sum().sort_values(ascending=False)
print(total)
fig, ax = plt.subplots(1, 2, figsize=(15, 5))
sns.countplot(data=df, x="Gender", hue="Gender", ax=ax[0])
ax[0].set_title("Number of Orders by Gender")
sns.barplot(data=df, x="Gender", y="Amount", estimator="sum",hue='Gender' ,ax=ax[1])
ax[1].set_title("Total Amount Spent by Gender")
for a in ax: label(a)
plt.tight_layout()
plt.show()

# %% [markdown]
# ## 2. Age group: who purchases most?

# %%
total = df.groupby("Age Group")["Amount"].sum().sort_values(ascending=False)
print(total)
fig, ax = plt.subplots(1, 2, figsize=(15, 5))
sns.countplot(data=df, x="Age Group", hue="Gender", ax=ax[0])
ax[0].set_title("Age Group Wise Orders")
sns.barplot(data=df, x="Age Group", y="Amount", estimator="sum", errorbar=None, hue="Gender", ax=ax[1])
ax[1].set_title("Total Amount Spent by Age Group")
for a in ax: label(a)
plt.tight_layout()
plt.show()

# %% [markdown]
# ## 3. State: top 10 by orders and revenue

# %%
fig, ax = plt.subplots(1, 2, figsize=(16, 5))
for a, col in zip(ax, ["Orders", "Amount"]):
    top = df.groupby("State")[col].sum().nlargest(10)
    print(top.head(3))
    sns.barplot(x=top.values, y=top.index, ax=a)
    a.set_title(f"Top 10 states by {col}")
    label(a)
plt.tight_layout()
plt.show()

# %% [markdown]
# ## 4. Marital status
# The data codes this as 0 and 1, with no key explaining which is married.

# %%
total = df.groupby("Marital_Status")["Amount"].sum().sort_values(ascending=False)
print(total)
fig, ax = plt.subplots(1, 2, figsize=(15, 5))
sns.countplot(data=df, x="Marital_Status", hue="Gender", ax=ax[0])
ax[0].set_title("Marital Status count")
sns.barplot(data=df, x="Marital_Status", y="Amount", hue="Gender", estimator="sum", errorbar=None, ax=ax[1])
ax[1].set_title("Total Amount Spent by Marital Status")
for a in ax: label(a)
plt.tight_layout()
plt.show()

# %% [markdown]
# ## 5. Occupation

# %%
count = df["Occupation"].value_counts().head(10)
total = df.groupby("Occupation")["Amount"].sum().nlargest(10)
print(total.head(3))
fig, ax = plt.subplots(1, 2, figsize=(17, 6))
sns.barplot(x=count.values, y=count.index, ax=ax[0])
ax[0].set_title("Occupation Wise order")
sns.barplot(x=total.values, y=total.index, ax=ax[1])
ax[1].set_title("Total Amount sales by Occupation")
for a in ax: label(a)
plt.tight_layout()
plt.show()

# %% [markdown]
# ## 6. Product category (top 10)

# %%
count = df["Product_Category"].value_counts().head(10)
total = df.groupby("Product_Category")["Amount"].sum().nlargest(10)
print(total.head(3))
fig, ax = plt.subplots(1, 2, figsize=(17, 6))
sns.barplot(x=count.values, y=count.index, ax=ax[0])
ax[0].set_title("Total Product sold")
sns.barplot(x=total.values, y=total.index, ax=ax[1])
ax[1].set_title("Top 10 Revenue Generating Categorys")
for a in ax: label(a)
plt.tight_layout()
plt.show()

# %% [markdown]
# # Further exploration
# ## Q1. Which age group contributes most to each category, by gender?

# %%
t = df.pivot_table(index="Product_Category", columns=["Gender", "Age Group"], values="Amount", aggfunc="sum", fill_value=0)
top = t.idxmax(axis=1).str.join(" ")
print(top)
for g in ["F", "M"]:
    print(g, t[g].idxmax(axis=1).value_counts().to_dict())
plt.figure(figsize=(16, 8))
sns.heatmap(t / 1e5, cmap="Blues")
plt.title("Amount (lakh) by category, gender and age group")
plt.tight_layout()
plt.show()

# %% [markdown]
# ## Q2. Spending by marital status across age groups

# %%
t = df.pivot_table(index="Age Group", columns="Marital_Status", values="Amount", aggfunc="sum")
print(t)
t.plot(kind="bar", figsize=(10, 5), title="Total amount by age group and marital status")
plt.show()

# %% [markdown]
# **Answer:** group 0 spends more than group 1 in every age group, and 26-35 is highest in both.

# %% [markdown]
# ## Q3. State growth and seasonal spikes
# **This cannot be answered:** the dataset has no date column, so growth over time and seasonality cannot be measured.

# %% [markdown]
# ## Q4. Do occupations prefer particular categories?

# %%
share = pd.crosstab(df["Occupation"], df["Product_Category"], values=df["Amount"], aggfunc="sum", normalize="index").fillna(0) * 100
print(share.idxmax(axis=1).value_counts())
plt.figure(figsize=(16, 7))
sns.heatmap(share, cmap="Greens")
plt.title("Share of each occupation's spending by category (%)")
plt.tight_layout()
plt.show()

# %% [markdown]
# **Answer:** Food takes the largest share of spending in all 15 occupations, so the top preference does not differ.

# %% [markdown]
# ## Q5. Is age related to spending, by gender?

# %%
print("All:", round(df["Age"].corr(df["Amount"]), 3))
for g, d in df.groupby("Gender"):
    print(g, round(d["Age"].corr(d["Amount"]), 3))
sns.lmplot(data=df, x="Age", y="Amount", hue="Gender", scatter_kws={"s": 5, "alpha": 0.2}, height=5, aspect=2)
plt.show()

# %% [markdown]
# **Answer:** there is almost no linear relationship between age and amount (correlation 0.03; women 0.02, men 0.05).

# %% [markdown]
# ## Conclusion
# - Women account for about 70% of sales.
# - Ages 26-35 spend the most.
# - Uttar Pradesh leads in both orders and revenue.
# - IT Sector is the top occupation.
# - Food earns the most revenue, while Clothing & Apparel has the most purchases. 
# These are separate results. As a profile to target: women aged 26-35.