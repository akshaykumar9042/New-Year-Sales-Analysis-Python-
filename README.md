[README.md](https://github.com/user-attachments/files/36896412/README.md)
# 🎉 New Year Sales Analysis (Python)

Exploratory analysis of New Year sales data to understand who buys, where they are and what they buy.

## 🎯 Problem
Which customers, states and product categories bring in the most sales, so that marketing and stock can be planned around them?

## 🛠️ Tools
Python, pandas, NumPy, matplotlib, seaborn, VS Code

## 🧹 Data Cleaning
- Checked for missing values
- Removed two unneeded columns (`Status`, `unnamed1`)
- Dropped rows with missing values and converted `Amount` to integer
- Final data: **11,239 records**

## ❓ Questions Solved

### 1. Which gender has higher purchasing power?
**What I did:** Counted purchases and summed `Amount` by gender.

**Result:** Women spent ₹7.43 crore (70% of sales) against ₹3.19 crore by men.

![gender](gender.png)

### 2. Which age group buys the most?
**What I did:** Compared purchases and total amount by age group, split by gender.

**Result:** Ages **26-35** spent the most, ₹4.26 crore (40% of sales).

![age](age.png)

### 3. Which states give the most orders and revenue?
**What I did:** Grouped by state and ranked the top 10 by `Orders` and `Amount`.

**Result:** By revenue: **Uttar Pradesh** (₹1.94 crore), **Maharashtra** (₹1.44 crore), **Karnataka** (₹1.35 crore).

![state](state.png)

### 4. How does marital status affect spending?
**What I did:** Compared counts and total amount for each status, split by gender.

**Result:** Group `0` spent ₹6.21 crore and group `1` spent ₹4.41 crore. The data does not say which code means married.

![marital](marital.png)

### 5. Which occupations contribute most?
**What I did:** Compared purchases and total amount by occupation.

**Result:** **IT Sector** (₹1.48 crore), **Healthcare** (₹1.30 crore), **Aviation** (₹1.26 crore).

![occupation](occupation.png)

### 6. Which product categories are most popular and earn the most revenue?
**What I did:** Compared the top 10 categories by number of purchases and total amount.

**Result:** **Clothing & Apparel** had the most purchases (2,655), while **Food** (₹3.39 crore) earned the most revenue.

![product](product.png)

### 7. Which age group contributes most to each category, by gender?
**What I did:** Built a pivot table and heatmap of amount by category, gender and age group.

**Result:** Women aged 26-35 lead most categories. Men aged 26-35 lead Books and Hand & Power Tools, and women aged 36-45 lead Tupperware.

![category_age_gender](category_age_gender.png)

## ✅ Conclusion
Women, customers aged 26-35, Uttar Pradesh, the IT Sector and the Food category each lead in sales. These are separate results, and they point to useful groups to target.

## ▶️ How to Run
Keep `New Year Sales Data.csv` next to `sales.py`, open the folder in VS Code and run the file.

## 👤 Author
[akshaykumar9042](https://github.com/akshaykumar9042)
