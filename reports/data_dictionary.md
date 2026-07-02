# Data Dictionary
## 1. dim_fund

**Source File:** `01_fund_master_cleaned.csv`

| Column | Data Type | Description |
|--------|-----------|-------------|
| amfi_code | INTEGER | Unique AMFI code of fund |
| fund_house | TEXT | Name of fund house |
| scheme_name | TEXT | Name of mutual fund scheme |
| category | TEXT | Fund category |
| sub_category | TEXT | Fund sub-category |
| plan | TEXT | Direct or Regular plan |
| launch_date | TEXT | Launch date of fund |
| benchmark | TEXT | Benchmark index |
| expense_ratio_pct | REAL | Expense ratio (%) |
| exit_load_pct | REAL | Exit load (%) |
| min_sip_amount | INTEGER | Minimum SIP amount |
| min_lumpsum_amount | INTEGER | Minimum lumpsum amount |
| fund_manager | TEXT | Fund manager |
| risk_category | TEXT | Risk level |
| sebi_category_code | TEXT | SEBI category code |

Primary Key : **amfi_code**

## 2. fact_nav

**Source File:** `02_nav_cleaned_history.csv`

| Column | Data Type | Description |
|--------|-----------|-------------|
| amfi_code | INTEGER | AMFI code |
| date | TEXT | NAV date |
| nav | REAL | Net Asset Value |

Primary Key : **(amfi_code, date)**
Foreign Key : **amfi_code - dim_fund**

## 3. fact_performance

**Source File:** `07_cleaned_scheme_performance.csv`

| Column | Data Type | Description |
|--------|-----------|-------------|
| amfi_code | INTEGER | AMFI code |
| scheme_name | TEXT | Scheme name |
| fund_house | TEXT | Fund house |
| category | TEXT | Category |
| plan | TEXT | Plan type |
| return_1yr_pct | REAL | 1 Year Return |
| return_3yr_pct | REAL | 3 Year Return |
| return_5yr_pct | REAL | 5 Year Return |
| benchmark_3yr_pct | REAL | Benchmark Return |
| alpha | REAL | Alpha |
| beta | REAL | Beta |
| sharpe_ratio | REAL | Sharpe Ratio |
| sortino_ratio | REAL | Sortino Ratio |
| std_dev_ann_pct | REAL | Standard Deviation |
| max_drawdown_pct | REAL | Maximum Drawdown |
| aum_crore | REAL | AUM (Crore ₹) |
| expense_ratio_pct | REAL | Expense Ratio |
| morningstar_rating | INTEGER | Morningstar Rating |
| risk_grade | TEXT | Risk Grade |
| expense_flag | TEXT | Expense Flag |

Primary Key : **amfi_code**
Foreign Key : **amfi_code - dim_fund**

## 4. fact_transaction

**Source File:** `08_investor_transactions_cleaned.csv`

| Column | Data Type | Description |
|--------|-----------|-------------|
| transaction_id | INTEGER | Transaction ID |
| investor_id | INTEGER | Investor ID |
| transaction_date | TEXT | Transaction date |
| amfi_code | INTEGER | AMFI code |
| transaction_type | TEXT | SIP / Lumpsum / Redemption |
| amount_inr | REAL | Transaction amount |
| state | TEXT | State |
| city | TEXT | City |
| city_tier | TEXT | City Tier |
| age_group | TEXT | Age Group |
| gender | TEXT | Gender |
| annual_income_lakh | REAL | Annual Income |
| payment_mode | TEXT | Payment Mode |
| kyc_status | TEXT | KYC Status |

Primary Key : **transaction_id**
Foreign Key : **amfi_code - dim_fund**

## Database

**Database Name:** `bluestock_mf.db`
**Database Used:** SQLite
**Python Library:** SQLAlchemy

## Files Used

- 01_fund_master_cleaned.csv
- 02_nav_cleaned_history.csv
- 07_cleaned_scheme_performance.csv
- 08_investor_transactions_cleaned.csv

Project: **Mutual Fund Analytics**