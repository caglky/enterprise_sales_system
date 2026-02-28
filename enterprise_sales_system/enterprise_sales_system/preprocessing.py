import pandas as pd
import numpy as np

def clean_data(infoDF):
    try:
        print("Missing values: ")
        print(infoDF.isna().sum())
        
        if infoDF["Expenses"].isna().sum()>0:
            avrValue= infoDF["Expenses"].mean()
            infoDF["Expenses"] = infoDF["Expenses"].fillna(avrValue)
            
        infoDF["City"] = infoDF["City"].astype(str).str.strip().str.title()
        infoDF["Product"] = infoDF["Product"].astype(str).str.strip().str.title()

        infoDF["Expenses_with_taxis"] = infoDF["Expenses"]* 1.2
        
        print("New column created: ")
        
        return infoDF
        
    except Exception as e:
        print("Error!!!", e)
        return infoDF
        