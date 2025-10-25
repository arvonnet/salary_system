# Salary Calculation System - Explained in Simple Terms

## Overview
This document explains how the salary calculation system works in simple, easy-to-understand language. Think of it as a step-by-step guide to how your salary is calculated.

---

## 🏢 Company Information
**Company**: GEEKS SOLUTIONS  
**System**: Automated Salary Calculation  
**Purpose**: Calculate monthly salaries for employees with proper deductions

---

## 📊 How Salary Calculation Works

### Step 1: Basic Salary Structure
Every employee's salary is divided into different components:

#### **Basic Salary (40% of Monthly Salary)**
- This is the core salary amount
- Example: If monthly salary is ₹40,000, basic salary = ₹40,000 × 0.40 = ₹16,000

#### **House Rent Allowance - HRA (36% of Monthly Salary)**
- Money given to help with rent expenses
- Example: ₹40,000 × 0.36 = ₹14,400

#### **Other Allowances (6% each of Monthly Salary)**
- **Mobile & Broadband**: ₹40,000 × 0.06 = ₹2,400
- **Books & Periodicals**: ₹40,000 × 0.06 = ₹2,400
- **Conveyance Allowance**: ₹40,000 × 0.06 = ₹2,400
- **Washing Allowance**: ₹40,000 × 0.06 = ₹2,400

**Total Allowances**: ₹2,400 × 4 = ₹9,600

---

### Step 2: Deductions Calculation

#### **Provident Fund (PF)**
- **Employee PF**: 12% of (Monthly Salary - HRA + Extra - Leave Deduction)
- **Employer PF**: 12% of the same amount
- **PF Flag**: If set to 'N', no PF is deducted. If 'Y', PF is calculated.
- **Maximum PF**: ₹1,800 per month (capped at ₹15,000 salary)

#### **ESIC (Employee State Insurance Corporation)**
- **Employee ESIC**: 0.75% of (Basic + HRA + Mobile + Books)
- **Employer ESIC**: 3.25% of the same amount
- **ESIC Cap**: ₹21,000 (if salary components exceed this, uses fixed amounts)
- **Current Setting**: ESIC cap amount is ₹0 (no ESIC deduction)

#### **Professional Tax**
- **For Male Employees**:
  - Salary ≤ ₹7,500: ₹0
  - Salary ₹7,501 - ₹10,000: ₹175
  - Salary > ₹10,000: ₹200 (₹300 in February)
- **For Female Employees**:
  - Salary ≤ ₹25,000: ₹0
  - Salary > ₹25,000: ₹200 (₹300 in February)

#### **Leave Deduction**
- Calculated as: (Monthly Salary ÷ Days in Month) × Number of Leaves Taken
- Example: ₹40,000 ÷ 31 days × 2 leaves = ₹2,581

---

### Step 3: Final Calculations

#### **Total Earnings**
= Basic Salary + HRA + Mobile + Books + Conveyance + Washing + Extra

#### **Total Deductions**
= Employee PF + ESIC + Professional Tax + Leave Deduction + TDS + Other Deductions

#### **Net Salary**
= Total Earnings - Total Deductions

---

## 📋 Real Example Calculation

Let's calculate the salary for **Abhijeet Kiran Ahirrao (GS03)**:

### **Input Data:**
- Monthly Salary: ₹40,000
- PF Flag: N (No PF)
- Leaves: 0
- Extra: ₹0
- TDS: ₹0
- Other Deduction: ₹0
- Gender: Male
- Month: October (not February)

### **Step-by-Step Calculation:**

#### **1. Basic Salary Components:**
- Basic Salary: ₹40,000 × 0.40 = ₹16,000
- HRA: ₹40,000 × 0.36 = ₹14,400
- Mobile & Broadband: ₹40,000 × 0.06 = ₹2,400
- Books & Periodicals: ₹40,000 × 0.06 = ₹2,400
- Conveyance Allowance: ₹40,000 × 0.06 = ₹2,400
- Washing Allowance: ₹40,000 × 0.06 = ₹2,400

#### **2. Deductions:**
- **Employee PF**: ₹0 (PF Flag = N)
- **Employer PF**: ₹0 (PF Flag = N)
- **ESIC**: ₹0 (cap amount = ₹0)
- **Professional Tax**: ₹200 (Male, salary > ₹10,000, not February)
- **Leave Deduction**: ₹0 (no leaves taken)
- **TDS**: ₹0
- **Other Deduction**: ₹0

#### **3. Final Calculation:**
- **Total Earnings**: ₹16,000 + ₹14,400 + ₹2,400 + ₹2,400 + ₹2,400 + ₹2,400 + ₹0 = ₹40,000
- **Total Deductions**: ₹0 + ₹0 + ₹200 + ₹0 + ₹0 + ₹0 = ₹200
- **Net Salary**: ₹40,000 - ₹200 = ₹39,800

---

## 🔧 System Features

### **Automatic Calculations**
- All calculations are done automatically by the system
- No manual intervention required
- Consistent results every time

### **Flexible Parameters**
- PF can be enabled/disabled per employee
- Different professional tax rates for different salary ranges
- Leave deductions calculated automatically

### **Professional Tax Rules**
- Based on Indian tax laws
- Different rates for male and female employees
- Special rate for February (₹300 instead of ₹200)

### **ESIC Rules**
- Based on Indian labor laws
- Calculated on salary components
- Has maximum limits (caps)

---

## 📈 Salary Adjustment Logic

### **Why Basic Salary and HRA are Adjusted?**

The system adjusts the final basic salary and HRA by subtracting portions of employer contributions:

#### **Original Logic:**
- Basic Salary = Initial Basic - (Employer PF × 0.40) - (ESIC Employer × 0.40)
- HRA = Initial HRA - (Employer PF × 0.36) - (ESIC Employer × 0.36)

#### **Why This Happens:**
- Employer contributions (PF and ESIC) are costs to the company
- These costs are proportionally deducted from salary components
- This ensures the total cost to company remains within budget

#### **Example:**
If Employer PF = ₹1,800 and ESIC Employer = ₹683:
- Basic Salary Adjustment = ₹1,800 × 0.40 + ₹683 × 0.40 = ₹720 + ₹273 = ₹993
- HRA Adjustment = ₹1,800 × 0.36 + ₹683 × 0.36 = ₹648 + ₹246 = ₹894

---

## 🎯 Key Points to Remember

1. **Salary Structure**: 40% Basic + 36% HRA + 24% Other Allowances = 100%
2. **PF is Optional**: Can be enabled/disabled per employee
3. **Professional Tax**: Varies by gender and salary amount
4. **ESIC**: Currently set to ₹0 (no deduction)
5. **Leave Deduction**: Calculated per day basis
6. **Net Salary**: What employee actually receives after all deductions

---

## 🔍 Troubleshooting Common Questions

### **Q: Why is my basic salary less than 40% of monthly salary?**
**A**: The system adjusts basic salary by subtracting employer contribution costs. This is part of the original calculation logic.

### **Q: Why is ESIC showing ₹0?**
**A**: The system is configured with ESIC cap amount as ₹0, meaning no ESIC deduction is applied.

### **Q: Why is PF ₹0 when I have PF Flag as Y?**
**A**: Check if the PF calculation base amount exceeds the cap (₹15,000). If it does, the cap amount (₹1,800) is used.

### **Q: How are leave deductions calculated?**
**A**: (Monthly Salary ÷ Days in Month) × Number of Leaves Taken

---

## 📞 Support

For any questions about salary calculations, please contact the HR Department.

---

*This document explains the salary calculation system used by GEEKS SOLUTIONS. All calculations follow Indian labor laws and company policies.*

