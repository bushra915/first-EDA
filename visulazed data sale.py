# Step 1:analysis
import pandas as pd
from ydata_profiling import ProfileReport
df = pd.read_csv("rollingsales_manhattan.csv", skiprows=4)
df.rename(columns={'APART\nMENT\nNUMBER':'APARTMENT_NUMBER', 'SALE\nPRICE':'SALE_PRICE'}, inplace=True)
print("column of data:",df.columns)
print("shape of data:",df.shape)
print("missingValues:",df.isnull().sum())
#data quality check
print("after removing duplicates",df.drop_duplicates())
print(df.info())
print("show statistical values:")
print(df.describe())
#outlier detection
numeric_col=df.select_dtypes(include=['int64','float64',]).columns
outliers=pd.DataFrame()
for columns in numeric_col:
    q1=df[columns].quantile(0.25)
    q3=df[columns].quantile(0.75)
    iqr=q3-q1
    lower_bound=q1-1.5*iqr
    upper_bound=q3+1.5*iqr
    outlier_rows=df[(df[columns]<lower_bound)|(df[columns]>upper_bound)]
    outliers=pd.concat([outliers,outlier_rows])
print("outlier detected:")
print("outliers",outliers)
df_clean=df.drop(outliers.index)
print("cleaned",df_clean)
Profile=ProfileReport(df,title="sales")
Profile.to_file("sales.html")