#####var 3


import pandas as pd
import numpy as np

####first table
prob = pd.read_csv('prob_03.csv', header=None)
# print(prob.to_string())

####second table
table = pd.read_csv('table_03.csv', header=None)
# print(table.to_string())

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
# print(P_C)
P_C = np.array(P_C)
#print(P_C)
#print(P_C.sum())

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
# print(P_M_C[1][0])
# print(P_m_k[2][4])
# print(P_m_k[4][4])

####3 (b)
P_M_C_conditional = np.zeros((20, 20))
for M in range(20):
    for C in range(20):
        P_M_C_conditional[M][C] = P_M_C[M][C] / P_C[C]

# checking = []
# for i in range(20):
#     for _ in P_M_C_conditional:
#         checking.append(_[i])
#     print(sum(checking))
#     checking = []

df = pd.DataFrame(P_M_C_conditional.T, index = [f'C_{i}' for i in range(20)], columns = [f'M_{i}' for i in range(20)])
print('Таблиця ймовірностей P(M|C)')
print(df.round(2).to_string())

####4 
'''Deterministic'''
max_P_for_C = df.max(axis=1)
possible_M_for_C = df.idxmax(axis=1)
res = pd.DataFrame({'Шифротекст': df.index, 'Найбільш ймовірний відкритий текст': possible_M_for_C.values, 'Ймовірність': max_P_for_C.values})
print('Знайдена оптимальна детерміністична вирішуюча функція у вигляді таблиці')
print()
print(res.to_string(index=False, justify='center'))

'''Stochastic'''
res_2 = pd.DataFrame(0.00, index = df.index, columns = df.columns)
for i in range(20):
    C_row = df.loc[f'C_{i}']
    mx_row = C_row.max()
    possible_mx_row = C_row[np.isclose(C_row, mx_row)]
    amount_of_max_in_row = len(possible_mx_row)
    indexes = possible_mx_row.index
    probability = 1 / amount_of_max_in_row
    res_2.loc[f'C_{i}', indexes] = probability
# print('Знайдена оптимальна стохастична вирішуюча функція у вигляді таблиці')
# print()
# print(res_2.round(2).to_string())   

###### part 4
best_p_cond = max_P_for_C.to_numpy()          # P(delta_0(C) | C)
aver_det = float(np.sum(P_C * (1.0 - best_p_cond)))
print(f"\nСередні втрати детерміністична: {aver_det:.6f}")


expected_hit_per_c = (df.to_numpy() * res_2.to_numpy()).sum(axis=1)
aver_stoch = float(np.sum(P_C * (1.0 - expected_hit_per_c)))
print(f"\nСередні втрати стохастична: {aver_stoch:.6f}")

