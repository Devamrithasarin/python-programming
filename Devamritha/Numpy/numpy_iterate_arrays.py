import numpy as np

numbers_array = np.array([10,20,30,40])
for number in numbers_array:
    print(number)

#2-D
table_array = np.array([
    [1,2],
    [3,4]
])
for row in table_array:
    print(row)

#nested loop to access each element
for row in table_array:
    for item in row:
        print(item)

three_d_array = np.array([
    [
        [1,2],
        [3,4]
    ],
    [
        [5,6],
        [7,8]
    ]
])



