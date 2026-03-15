import numpy as np

def optimal_rate(capital, duree):

    best_rate = 0.05
    best_profit = -1

    for taux in np.linspace(0.03,0.15,100):

        profit = capital * taux * duree/12

        if profit > best_profit:
            best_profit = profit
            best_rate = taux

    return best_rate