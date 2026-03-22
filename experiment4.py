experiment4

q1.
import numpy as np
import matplotlib.pyplot as plt

X=np.array([[1,1],[2,1],[2,3],[3,3]])
y=np.array([1,1,-1,-1])

w=np.array([1,-1])
b=0

print("W1 =",w[0])
print("W2 =",w[1])
print("b =",b)

print("Constraint Values Yi(W.X+b)")
for i in range(len(X)):
    print(y[i]*(np.dot(w,X[i])+b))

x=np.linspace(0,4,100)
decision=(x-b)/1
margin1=(x-b-1)/1
margin2=(x-b+1)/1

plt.figure(figsize=(8,6))
plt.scatter(X[y==1][:,0],X[y==1][:,1],s=200,marker='o',label="+1 Class")
plt.scatter(X[y==-1][:,0],X[y==-1][:,1],s=200,marker='s',label="-1 Class")
plt.scatter(X[1][0],X[1][1],s=400,edgecolors='black',facecolors='none')
plt.scatter(X[2][0],X[2][1],s=400,edgecolors='black',facecolors='none')
plt.plot(x,decision,linewidth=3,label="Decision Boundary")
plt.plot(x,margin1,'--',linewidth=2,label="Margin")
plt.plot(x,margin2,'--',linewidth=2)
plt.title("Hard Margin Support Vector Machine",fontsize=16)
plt.xlabel("X1",fontsize=13)
plt.ylabel("X2",fontsize=13)
plt.grid(True,alpha=0.3)
plt.legend()
plt.show()

q2
import numpy as np
import matplotlib.pyplot as plt

X=np.array([2,4,0,1])
y=np.array([1,1,-1,-1])

w=2
b=-3

print("W =",w)
print("b =",b)

print("Constraint Values Yi(WXi+b)")
for i in range(len(X)):
    print(y[i]*(w*X[i]+b))

print("Support Vectors:",1,2)

x=np.linspace(-1,5,200)
decision=( -b )/w
margin1=(1-b)/w
margin2=(-1-b)/w

plt.figure(figsize=(10,5))
plt.scatter(X[y==1],np.ones_like(X[y==1]),s=250,marker='o',label="+1 Class")
plt.scatter(X[y==-1],-np.ones_like(X[y==-1]),s=250,marker='s',label="-1 Class")
plt.axvline(decision,linewidth=3,label="Decision Boundary")
plt.axvline(margin1,linestyle="--",linewidth=2,label="Margin")
plt.axvline(margin2,linestyle="--",linewidth=2)
plt.scatter(2,1,s=400,edgecolors='black',facecolors='none')
plt.scatter(1,-1,s=400,edgecolors='black',facecolors='none')
plt.title("1D Hard Margin Support Vector Machine",fontsize=16)
plt.xlabel("X",fontsize=13)
plt.yticks([-1,1])
plt.grid(True,alpha=0.3)
plt.legend()
plt.show()

q3
import numpy as np

X=np.array([[0,-1,1],[0,2,-1],[-1,0,2]])
y=np.array([1,-1,-1])
a=np.array([0.2,0.8,0.4])
b=0

w=np.sum((a*y)[:,None]*X,axis=0)

print("Weight Vector:",w)

for i in range(len(X)):
    f=np.sum(a*y*np.dot(X,X[i]))+b
    c=1 if f>0 else -1
    print("X",i+1,"=",X[i],"f(x)=",f,"Predicted Class =",c)
     
Weight Vector: [ 0.4 -1.8  0.2]
X 1 = [ 0 -1  1] f(x)= 2.0 Predicted Class = 1
X 2 = [ 0  2 -1] f(x)= -3.8 Predicted Class = -1
X 3 = [-1  0  2] f(x)= 0.0 Predicted Class = -1

import numpy as np

X=np.array([[0,-1,1],[0,2,-1],[-1,0,2]])
w=np.array([0.4,-1.8,0.2])
b=0

print("Weight Vector:",w)

for i in range(len(X)):
    f=np.dot(w,X[i])+b
    c=1 if f>0 else -1
    print("X",i+1,"=",X[i],"f(x)=",f,"Predicted Class =",c)