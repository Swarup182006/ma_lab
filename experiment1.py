#experiment1
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

X = np.array([1,2,3,4,5]).reshape(-1,1)
Y = np.array([2,4,5,4,5])

model = LinearRegression()
model.fit(X,Y)

m = model.coef_[0]
b = model.intercept_

print("Regression Line: y =", m, "* x +", b)

Y_pred = model.predict(X)

MSE = mean_squared_error(Y, Y_pred)
MAE = mean_absolute_error(Y, Y_pred)
RMSE = np.sqrt(MSE)
R2 = r2_score(Y, Y_pred)

n = len(Y)
p = 1

Adj_R2 = 1 - (1-R2)*(n-1)/(n-p-1)
SEE = np.sqrt(np.sum((Y-Y_pred)**2)/(n-2))

print("MSE =", MSE)
print("MAE =", MAE)
print("RMSE =", RMSE)
print("R2 =", R2)
print("Adjusted R2 =", Adj_R2)
print("SEE =", SEE)

plt.scatter(X,Y,label="Actual Data")
plt.plot(X,Y_pred,label="Regression Line")
plt.xlabel("X")
plt.ylabel("Y")
plt.title("Linear Regression")
plt.legend()
plt.show()