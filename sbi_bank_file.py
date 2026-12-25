import pandas as pd
df=pd.read_csv("ADFC_BANK_REPAYMENT_HISTORY_csv.csv")
print(df.to_string())
print(df.shape)
print(df.head())
print(df.tail())
print(df.columns)
print(df.describe())
print(df.info())
da= pd.read_excel("ADFC BANK CUSTOMERS SHEET.xlsx")
print(da.head())
# pip install openpyxl 
# import openpyxl as op
import openpyxl as op