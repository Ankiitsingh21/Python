import numpy as np
"""
arr = np.array([1,2,3,4,5,6,7,8])
print(arr[1:7:5])
"""
"""
arr=np.array([[1,2,3,4],[5,6,7,8]])
print(arr[1,3])
"""
"""
arr=np.array([1,2,3,4,5,6])
newarr=np.array_split(arr,3)
print(newarr)
"""
"""
arr1=np.array([1,2,3])
arr2=np.array([4,5,6])
arr=np.concatenate((arr1,arr2))
print(arr)
"""
#arr = np.array([[[1, 2, 3], [4, 5, 6]], [[1, 2, 3], [4, 5, 6]]])
#print(arr)
#print(type(arr))
"""create a 3d array"""
arr1= np.array([1,2,3])
arr =np.array([[1,2,3],[4,5,6],[7,8,9]])
arr3= np.array([[[1,2,3],[4,5,6]],[[7,8,9],[1,2,3]]])
print(arr3)