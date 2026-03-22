#expermiment2
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

X=np.array([1,2,3]).reshape(-1,1)
Y=np.array([[2,3],[4,5],[6,7]])

model=LinearRegression()
model.fit(X,Y)

pred=model.predict(X)

print("Predicted Y1 and Y2:")
print(pred)

x_line=np.linspace(1,3,100).reshape(-1,1)
y_line=model.predict(x_line)

plt.figure(figsize=(10,6))
plt.scatter(X,Y[:,0],s=120)
plt.scatter(X,Y[:,1],s=120)
plt.plot(x_line,y_line[:,0],linewidth=3)
plt.plot(x_line,y_line[:,1],linewidth=3)
plt.title("Multivariate Linear Regression Prediction",fontsize=16)
plt.xlabel("X",fontsize=13)
plt.ylabel("Predicted Values",fontsize=13)
plt.grid(True,alpha=0.3)
plt.show()