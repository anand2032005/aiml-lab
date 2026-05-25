from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
import pandas as pd
import numpy as np

def gradient_descent(X,y,epochs=100,alpha=0.01):
    m,n = X.shape
    theta = np.zeros(n)
    cost_history = []

    for _ in range(epochs):
        pred = X.dot(theta)
        errors = pred - y
        gradient = (1/m) * X.T.dot(errors)
        theta -= alpha * gradient
        cost = (1/(2*m) * np.sum(errors**2))
        cost_history.append(cost)
    return theta,cost_history

data = pd.read_csv('diabetes.csv')

X = data.drop('Outcome', axis=1) 
y = data['Outcome'] 

# Handle missing values (if any) - optional step 
X.fillna(X.mean(), inplace=True)
 
# Standardize the features 
scaler = StandardScaler() 
X = scaler.fit_transform(X) 
 
# Split the dataset into training and testing sets 
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42) 

THETA, COST_HISTORY = gradient_descent(X_train,y_train)
print(THETA)

