#####var 3


import pandas as pd
import numpy as np

####first table
prob = pd.read_csv('prob_03.csv', header=None)
# print(prob.to_string())

####second table
table = pd.read_csv('table_03.csv', header=None)
print(table.to_string())

####3 (a)
'''P(M, k)'''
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
#print(P_m_k)

'''P(C)'''
P_C = [0] * 20
m_k_C = []
for C in range(20):
    for i in range(20):
        for j in range(20):
            if table.iloc[i, j] == C:
                m_k_C.append(P_m_k[i][j])
    P_C[C] = sum(m_k_C)
    m_k_C = []
print(P_C)
P_C = np.array(P_C)
print(P_C)
print(P_C.sum())

'''P(M, C)'''
P_M_C = np.zeros((20, 20))
m_k_C = []
for M in range(20):
    for C in range(20):
        for k in range(20):
            if table.iloc[k, M] == C:
                m_k_C.append(P_m_k[k][M])
        P_M_C[M][C] = sum(m_k_C)
        m_k_C = []
print(P_M_C[4][0])
print(P_m_k[2][4])
print(P_m_k[4][4])