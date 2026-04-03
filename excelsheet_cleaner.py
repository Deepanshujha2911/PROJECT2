#importing nessary libraries
import numpy as np
import pandas as pd

df = pd.read_csv("deepanshu2.csv")
print(df)
# print(df.dtypes)
#checking the missing values
print ("missing value in each column")
print(df.isnull().sum())

df['salary'] = df['salary'].fillna(df['salary'].mean())

df.replace([np.inf,-np.inf], np.nan,inplace=True)
df.fillna(df.mean(numeric_only=True),inplace=True)

# print(df['salary'].head(10))
# print(df['salary'].dtype)
 #remove duplicate records 
df.drop_duplicates(inplace=True)

df['salary']=pd.to_numeric(df['salary'],errors="coerce")
#replace negative salary
df['salary']= np.where(df['salary']<0,df['salary'].mean(),df['salary'])

salary_std=df['salary'].std()
salary_mean=df['salary'].mean()
lower_bound= salary_mean-(3*salary_std)
upper_bound= salary_mean+(3*salary_std)

df=df[(df['salary']>=lower_bound) & (df['salary']<=upper_bound)]
df.to_csv("cleaned-data.csv",index=False)
print("CSV file cleaned successfully")