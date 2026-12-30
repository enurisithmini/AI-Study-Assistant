from functools import reduce
expenses =[("rent", 1000), ("utilities", 200), ("groceries", 300)]
sum = reduce(lambda total, expense: total + expense[1], expenses, 0)
print(sum)   #1500