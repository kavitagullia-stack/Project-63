import matplotlib.pyplot as plt
import numpy as np
import seaborn as sb
import pandas as pd
result=pd.read_csv("Countries_Data.csv")
print(result.info())
print(result.head())
print(result.columns)
data1=result.loc[result["year"]==1952]
print(data1.head())
data2=result.loc[result["year"]==2007]
print(data2.head())
data4=result.loc[result["year"]==1995]
print(data4.head())
data3=data1.merge(data2,left_on="country",right_on="country")
print(data3.head())