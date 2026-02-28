import numpy as np
import pandas as pd

def generate_sales_data(n=20):
    customerIDs= np.random.randint(100000, 999999,size=n)
    products= np.random.choice(["Laptop", "Phone","Tablet","Monitor"],size=n)
    cities = np.random.choice(["Torino","Milano","Verona"], size=n)
    expenses=np.random.randint(100,999, size=n)
    month  =np.random.choice(["Jan","Feb","March","April","May","June","July","August","Sep","Oct","Nov","Dec"],size=n)

    infoDF= pd.DataFrame({
         "CustomerID": customerIDs,
         "Product" : products,
         "City" : cities,
         "Expenses" : expenses,
         "Month" : month
    })
    infoDF.loc [np.random.choice(infoDF.index, 3),"Expenses"] = np.nan
    infoDF.loc [np.random.choice(infoDF.index, 2),"Expenses"] = 10000
    return infoDF
