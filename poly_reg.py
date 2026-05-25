from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import PolynomialFeatures
import pandas as pd
import numpy as np

df = pd.read_csv('diabetes.csv')

X = df.drop('Outcome',axis=1)
y = df['Outcome']

def poly_reg(X,y):
    poly = PolynomialFeatures(degree=3)
    X = poly.fit_transform(X)
    return np.linalg.inv(X.T.dot(X)).dot(X.T).dot(y)

print(poly_reg(X,y))