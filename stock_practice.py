import yfinance as yf
import pandas as pd
from PIL.ImageMath import lambda_eval

#General
AAPL = yf.Ticker("AAPL")
AAPL_bs =AAPL.balancesheet
AAPL_fin = AAPL.financials # print(AAPL_fin.info)#yfinance裡面的內容
AAPL_cf = AAPL.cashflow
AAPL_net_income = AAPL_fin.loc["Net Income"]
AAPL_revenue = AAPL_fin.loc["Total Revenue"]
AAPL_fin.to_csv("AAPL_Financials.csv")
AAPL_bs.to_csv("AAPL_Balancesheet.csv")
AAPL_cf.to_csv("AAPL_CashFlow.csv")
#General

# EPS, 10yrs stable growth
Diluted_EPS = AAPL.financials.loc["Diluted EPS"] # 5年DPS
# for year, eps in Diluted_EPS.items(): #印出5年EPS, 好看模式
#     if pd.notna(eps):
#         print(f"{year.year}, EPS: {eps}")
# EPS

#Dividens, 10yrs stable growth
dividen = AAPL.dividends
annual_dividen = dividen.groupby(dividen.index.year).sum() # 每年dividen sum
annual_dividens = annual_dividen.loc[2015:2025] # 2015~2025 dividen
#Dividens

#Free Cashflow, 10yrs are positive
AAPL_op_cf = AAPL_cf.loc["Operating Cash Flow"]
AAPL_capitalEx = AAPL_cf.loc["Capital Expenditure"]
AAPL_FCF = AAPL_op_cf + AAPL_capitalEx
#Free Cashflow

#ROE, >15%
AAPL_equity = AAPL_bs.loc["Stockholders Equity"]
AAPL_ROE = AAPL_net_income / AAPL_equity *100
#ROE

#Interest coverage, >10, at least >4
AAPL_EBIT = AAPL_fin.loc["EBIT"]
AAPL_InterEX = AAPL_fin.loc["Interest Expense"]
AAPL_InterCover = AAPL_EBIT/AAPL_InterEX
#Interest coverage


#Net Margin, >20%, or >10% and keep growing up

net_margin = (AAPL_net_income / AAPL_revenue) *100
#Net Margin


# Print
print(f"EPS: \n{Diluted_EPS}")
print(f"Dividens: \n {annual_dividens}") # 印出10年Dividen
print(f"FCF: \n {AAPL_FCF}")

print(f"ROE: \n {AAPL_ROE.map(lambda x : f"{x:.2f}%")}")
print(f"Interest Coverage: \n {AAPL_InterCover}")
print(f"Net Margin: \n {net_margin.map(lambda x: f"{x:.2f}%")}")


