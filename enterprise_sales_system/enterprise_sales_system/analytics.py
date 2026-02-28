import numpy as np
import pandas as pd

def normalize_expenses(infoDF, col="Expenses"):
    x = infoDF[col].to_numpy(dtype=float)
    x_min = np.nanmin(x)
    x_max = np.nanmax(x)
    if x_max == x_min:
        return np.zeros_like(x)
    return (x - x_min)/(x_max - x_min)

def performance_scores(infoDF, col="Expenses"):
    x = infoDF[col].to_numpy(dtype=float)
    mu = np.nanmean(x)
    sigma = np.nanstd(x)

    if sigma==0:
        return np.zeros_like(x)
    return (x-mu)/ sigma

def city_sales(infoDF, col="Expenses"):
    return infoDF.groupby("City")[col].agg(TotalSales="sum",Average="mean",Count="count")

def product_sales(infoDF, col="Expenses"):
    return infoDF.groupby("Product")[col].agg(TotalSales="sum",Average="mean",Count="count")

def month_sales(infoDF, col="Expenses"):
    return infoDF.groupby("Month")[col].agg(TotalSales="sum",Average="mean",Count="count")