import numpy as np

# #1
# arr = np.array([1, 2, 3])
# print("Масив:", arr)
# print("Сума елементів:", arr.sum())

# #2
# arr = np.array([[1, 2, 3], [4, 5, 6]])
# print("Елемент [2,3] =", arr[1, 2])

# #3
# arr = np.zeros((3, 3))
# arr[1, 1] = 1
# print(arr)

# #4
# arr = np.ones((2, 4)) * 5
# print(arr)

# #5
# arr = np.random.rand(2, 3)
# arr = np.round(arr, 2)
# print(arr)

# #6
# arr = np.arange(0, 10, 2)
# print("Масив:", arr)
# print("Сума:", arr.sum())

# #7
# arr = np.random.rand(2, 3)
# print("Розмір:", arr.size)
# print("Форма:", arr.shape)
# print("Тип елементів:", arr.dtype)

#8
# arr_a = np.zeros((3, 3))
# arr_b = np.ones((3, 3))
# vert_stack = np.vstack((arr_a , arr_b))
# print(vert_stack)

#9
# arr_a = np.ones((2, 2))
# arr_b = np.zeros((2, 2))
# hor_stack = np.hstack((arr_a, arr_b))
# print(hor_stack)

#10
arr = np.random.rand(10) * 10
arr = np.round(arr, 2)
print("Масив:", arr)
print("Мінімум:", arr.min())
print("Максимум:", arr.max())
print("Середнє:", np.round(arr.mean(), 2))
