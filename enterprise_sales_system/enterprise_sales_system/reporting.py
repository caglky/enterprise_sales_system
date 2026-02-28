import numpy as np
import pandas as pd
import analytics 

def build_report(infoDF, col="Expenses"):
    citySales = analytics.city_sales(infoDF)
    productSales = analytics.product_sales(infoDF)

    bestCity = citySales.index[0]
    bestCityTotal = citySales.iloc[0]["TotalSales"]

    worstCity = citySales.index[-1]
    worstCityTotal = citySales.iloc[-1]["TotalSales"]

    bestProduct = productSales.index[0]
    bestProductTotal = productSales.iloc[0]["TotalSales"]

    overallAvr = infoDF["Expenses"].mean()
    riskyCities = citySales[citySales["Average"]< overallAvr].index.tolist()
    hasRisk = len(riskyCities)>0

    print("----REPORT----")
    print("Best City: ", bestCity, bestCityTotal)
    print("Worst City: ", worstCity, worstCityTotal)
    print("Best Product: ", bestProduct, bestProductTotal)
    print("Risk Exists: ", hasRisk)
    print("Risk Cities: ", riskyCities)

    return {
        "Best City": (bestCity, bestCityTotal),
        "Worst City": (worstCity, worstCityTotal),
        "Best Product": (bestProduct, bestProductTotal),
        "Risk Exists": (hasRisk),
        "Risk Cities": (riskyCities)

    }
    
    
    