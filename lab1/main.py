#####var 3


import pandas as pd
import numpy as np

####first table
prob = pd.read_csv('prob_03.csv', header=None)
print(prob.to_string())

####second table
table = pd.read_csv('table_03.csv', header=None)
#print(table.to_string())

####3 (a)
P_m_k = []
sup = []
for i in range(20):
    for j in range(20):
        p_m = prob.iloc[0, j]
        p_k = prob.iloc[1, i]
        sup.append(p_m * p_k)
    P_m_k.append(sup)
    sup = []

P_m_k = np.array(P_m_k)
print(P_m_k)
print(P_m_k.sum())
print(P_m_k[0][0])