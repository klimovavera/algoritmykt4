import numpy as np
import matplotlib.pyplot as plt
from typing import List, Tuple
import time

class InvestmentOptimizer:
    def __init__(self):
        pass
    
    def max_profit_1d(self, stocks, budget):
        n = len(stocks)
        dp = [0] * (budget + 1)
        selected = [[] for _ in range(budget + 1)]
        
        for i in range(n):
            cost, profit = stocks[i]
            for j in range(budget, cost - 1, -1):
                if dp[j] < dp[j - cost] + profit:
                    dp[j] = dp[j - cost] + profit
                    selected[j] = selected[j - cost] + [(cost, profit)]
        
        return dp[budget], selected[budget]
    
    def max_profit_2d(self, stocks, bonds, total_budget, risk_limit):
        max_stocks = int(total_budget * risk_limit / 100)
        
        n = len(stocks)
        dp = [[0] * (max_stocks + 1) for _ in range(n + 1)]
        
        for i in range(1, n + 1):
            cost, profit = stocks[i-1]
            for s in range(max_stocks + 1):
                dp[i][s] = dp[i-1][s]
                if s >= cost:
                    dp[i][s] = max(dp[i][s], dp[i-1][s-cost] + profit)
        
        best_stock_profit = 0
        best_stock_amount = 0
        
        for s in range(max_stocks + 1):
            if dp[n][s] > best_stock_profit:
                best_stock_profit = dp[n][s]
                best_stock_amount = s
        
        bonds_amount = total_budget - best_stock_amount
        bonds_profit = bonds_amount * bonds.yield_rate / 100
        total_profit = best_stock_profit + bonds_profit
        
        return total_profit, best_stock_amount, bonds_amount
    
    def max_profit_3d(self, stocks, bonds, total_budget, risk_limit, time_horizon):
        max_stocks = int(total_budget * risk_limit / 100)
        n = len(stocks)
        
        dp = [[[0] * (max_stocks + 1) for _ in range(time_horizon + 1)] for _ in range(n + 1)]
        
        for i in range(1, n + 1):
            cost, profit = stocks[i-1]
            profit_per_year = profit
            for t in range(1, time_horizon + 1):
                for s in range(max_stocks + 1):
                    dp[i][t][s] = dp[i-1][t][s]
                    if s >= cost:
                        dp[i][t][s] = max(dp[i][t][s], 
                                         dp[i-1][t][s-cost] + profit_per_year,
                                         dp[i][t-1][s] + profit_per_year)
        
        best_stock_amount = 0
        best_stock_profit = 0
        
        for s in range(max_stocks + 1):
            if dp[n][time_horizon][s] > best_stock_profit:
                best_stock_profit = dp[n][time_horizon][s]
                best_stock_amount = s
        
        bonds_amount = total_budget - best_stock_amount
        bonds_profit = bonds_amount * bonds.yield_rate / 100 * time_horizon
        total_profit = best_stock_profit + bonds_profit
        
        return total_profit, best_stock_amount, bonds_amount
    
    def greedy_1d(self, stocks, budget):
        stocks_sorted = sorted(stocks, key=lambda x: x[1]/x[0], reverse=True)
        remaining = budget
        profit = 0
        selected = []
        
        for cost, p in stocks_sorted:
            if cost <= remaining:
                selected.append((cost, p))
                profit += p
                remaining -= cost
        
        return profit, selected
    
    def visualize_profit_vs_budget(self, stocks, max_budget):
        budgets = list(range(50, max_budget + 1, 50))
        profits = []
        
        for budget in budgets:
            profit, _ = self.max_profit_1d(stocks, budget)
            profits.append(profit)
        
        plt.figure(figsize=(10, 6))
        plt.plot(budgets, profits, 'b-', linewidth=2, marker='o')
        plt.xlabel('Бюджет')
        plt.ylabel('Максимальная прибыль')
        plt.title('Зависимость прибыли от бюджета')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.show()

class Bond:
    def __init__(self, yield_rate):
        self.yield_rate = yield_rate

def test_algorithms():
    stocks = [(100, 10), (200, 30), (150, 20), (50, 5), (250, 40)]
    bond = Bond(5)
    budget = 300
    risk_limit = 50
    
    optimizer = InvestmentOptimizer()
    
    print("1. Одномерное ДП:")
    profit_1d, selected_1d = optimizer.max_profit_1d(stocks, budget)
    print(f"   Прибыль: {profit_1d}")
    print(f"   Выбранные акции: {selected_1d}")
    
    print("\n2. Двумерное ДП:")
    profit_2d, stocks_amount, bonds_amount = optimizer.max_profit_2d(stocks, bond, budget, risk_limit)
    print(f"   Прибыль: {profit_2d:.1f}")
    print(f"   Акции: {stocks_amount}, Облигации: {bonds_amount}")
    
    print("\n3. Трехмерное ДП (горизонт 2 года):")
    profit_3d, stocks_3d, bonds_3d = optimizer.max_profit_3d(stocks, bond, budget, risk_limit, 2)
    print(f"   Прибыль: {profit_3d:.1f}")
    print(f"   Акции: {stocks_3d}, Облигации: {bonds_3d}")
    
    print("\n4. Жадный алгоритм:")
    profit_greedy, selected_greedy = optimizer.greedy_1d(stocks, budget)
    print(f"   Прибыль: {profit_greedy}")
    print(f"   Выбранные акции: {selected_greedy}")
    
    print("\n5. Сравнение времени выполнения:")
    
    start = time.time()
    profit_dp, _ = optimizer.max_profit_1d(stocks, budget)
    time_dp = time.time() - start
    
    start = time.time()
    profit_greedy, _ = optimizer.greedy_1d(stocks, budget)
    time_greedy = time.time() - start
    
    print(f"   ДП: {time_dp:.6f} сек, прибыль: {profit_dp}")
    print(f"   Жадный: {time_greedy:.6f} сек, прибыль: {profit_greedy}")
    print(f"   Разница в прибыли: {profit_dp - profit_greedy}")
    
    print("\n6. Визуализация:")
    optimizer.visualize_profit_vs_budget(stocks, 500)

if __name__ == "__main__":
    test_algorithms()
