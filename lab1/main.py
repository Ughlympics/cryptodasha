#####var 3


import pandas as pd

####first table
prob = pd.read_csv('prob_03.csv', header=None)
print(prob.to_string())

####second table
table = pd.read_csv('table_03.csv', header=None)
print(table.to_string())