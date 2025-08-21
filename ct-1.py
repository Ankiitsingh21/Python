import numpy as np
#1d array;
arr = np.array([1,2,3])
#2d array;
arr1=np.array([[1,2,3],[4,5,6]])
#3d array;
arr2=np.array([[[1,2,3],[4,5,6]],[[7,8,9],[1,2,3]]])
print(arr)
print(arr1)
print(arr2)
#cocatenatin;
arr3=np.array([1,2,3])
arr4=np.array([4,5,6])
arr5=np.concatenate((arr3,arr4))
print(arr5)
#split;
arr6=np.array([1,2,3,4,5,6,7,8,9])
arr7=np.array_split(arr6,6)
print(arr7)
#acces array elements
print(arr6[3])
#access 2d array;
print(arr1[0,0])
print(arr1[0,2])
#slicing;
print(arr[0:2])
arr8=([1,2,3,4,5,6,7,8,9,10])
print(arr8[::4])
x=np.where(arr==3)
print(x)
#eigen value
m=np.array([[1,2],[2,3]])
print(m)
w,v=np.linalg.eig(m)
print("eigen value : ",w)
print("eigen vector : ",v)