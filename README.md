# Python Data & Visualization Tasks (FPL19, FPL20, FPL22)

This repository contains the complete Python implementations, verified sample input/output pairs, and generated charts for:
1. **FPL19:** NumPy Array Analyzer (`fpl19_numpy_analyzer.py`)
2. **FPL20:** Pandas Filtering and Sorting (`fpl20_pandas_filter_sort.py`)
3. **FPL22:** Sales Visualization with Matplotlib and Seaborn (`fpl22_sales_visualization.py`)

---

## Setup

```bash
python -m venv .venv
# Linux/macOS/Codespaces: source .venv/bin/activate
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

---

## Verified Sample Inputs & Outputs

### 1. FPL19: NumPy Array Analyzer (`python fpl19_numpy_analyzer.py`)

#### Sample Input 1 (Positive Integers)
```text
6
10 20 30 40 50 60
```
**Output:**
```text
Array: [10, 20, 30, 40, 50, 60]
Maximum: 60
Minimum: 10
Mean: 35.00
Elements at indices 1, 3, 5, ...: [20, 40, 60]
Array + 5 (vectorized): [15, 25, 35, 45, 55, 65]
```

#### Sample Input 2 (Contains Negative Numbers & Zero)
```text
5
-10 0 15 -5 20
```
**Output:**
```text
Array: [-10, 0, 15, -5, 20]
Maximum: 20
Minimum: -10
Mean: 4.00
Elements at indices 1, 3, 5, ...: [0, -5]
Array + 5 (vectorized): [-5, 5, 20, 0, 25]
```

#### Sample Input 3 (Minimum Length `n = 2`)
```text
2
-3 7
```
**Output:**
```text
Array: [-3, 7]
Maximum: 7
Minimum: -3
Mean: 2.00
Elements at indices 1, 3, 5, ...: [7]
Array + 5 (vectorized): [2, 12]
```

---

### 2. FPL20: Pandas Filtering and Sorting (`python fpl20_pandas_filter_sort.py`)

#### Sample Input 1 (Eligible Students)
```text
4
Asha 85 90
Rohan 55 80
Meera 72 75
Kabir 90 60
```
**Output:**
```text
Eligible Students:
 name  marks  attendance
 Asha     85          90
Meera     72          75
Total Eligible Count: 2
```

#### Sample Input 2 (No Eligible Students)
```text
3
Dev 59 95
Neha 80 74
Arjun 40 50
```
**Output:**
```text
No Eligible Students
```

#### Sample Input 3 (Tied Marks — Alphabetical Tie-Break)
```text
4
Zoya 85 88
Aman 85 92
Riya 70 80
Bina 85 75
```
**Output:**
```text
Eligible Students:
name  marks  attendance
Aman     85          92
Bina     85          75
Zoya     85          88
Riya     70          80
Total Eligible Count: 4
```

---

### 3. FPL22: Sales Visualization (`python fpl22_sales_visualization.py`)

> **Charts Note:** **`Sample Input 1`** below generated the submitted chart files [`sales_line.png`](sales_line.png) and [`sales_bar.png`](sales_bar.png).

#### Sample Input 1 (Chart-Generating Input — produced `sales_line.png` and `sales_bar.png`)
```text
4
Q1 1200.50
Q2 1850.00
Q3 1640.25
Q4 2100.75
```
**Output:**
```text
Total Sales: 6791.50
Highest Sales Label: Q4 (2100.75)
```

![Sales Trend by Category](sales_line.png)

![Sales Comparison by Category](sales_bar.png)

#### Sample Input 2 (Tied Highest Sales — selects first input)
```text
3
North 500
South 500
West 300
```
**Output:**
```text
Total Sales: 1300.00
Highest Sales Label: North (500.00)
```

#### Sample Input 3 (Zero & Decimal Values)
```text
4
Jan 0
Feb 450.5
Mar 320
Apr 450.5
```
**Output:**
```text
Total Sales: 1221.00
Highest Sales Label: Feb (450.50)
```
