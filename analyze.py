import pandas as pd
import numpy as np
import sys 
import datetime 
import seaborn as sns 
import scipy.stats as st 
pd.set_option('max_colwidth', 400)
customers = pd.read_csv('customers.csv',sep=';')
products = pd.read_csv('products.csv',sep=';')
transactions = pd.read_csv('transactions.csv',sep=';')
def displayDim(df):
    print("Le tab comporte {} observation(s) ou article(s)".format(df.shape[0]))
    print("Le tab comporte {} colonne(s)".format(df.shape[1]))
displayDim(customers)
displayDim(products)
displayDim(transactions)


