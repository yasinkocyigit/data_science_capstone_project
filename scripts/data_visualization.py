#!/usr/bin/env python
# coding: utf-8

# In[8]:


import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import os

# Create output directory if it doesn't exist
output_dir = 'results/1_data_visualization'
os.makedirs(output_dir, exist_ok=True)

# In[9]:


data = pd.read_csv('data/50_Startups.csv')


# In[10]:


data.head()


# ## Dataset Description
#
# This dataset contains various expenses and profitability data for 50 different startup companies.
#
# R&D Spend: The amount spent by the company on research and development.
# Administration: The amount spent on administrative expenses.
# Marketing Spend: The amount spent on marketing and advertising activities.
# State: The state in which the company operates (e.g., New York, California, Florida).
# Profit: The total profit earned by the company.
#
# This dataset can be used to analyze the relationships between various expense categories
# and profitability of startups. For example, it is suitable for examining the impact of
# R&D or marketing expenditures on profitability.  

# ## Task 1: R&D Spend vs Profit (Scatter Plot)
# A scatter plot showing the relationship between R&D expenditure and profit.

plt.figure(figsize=(10, 6))
plt.scatter(data['R&D Spend'], data['Profit'])
plt.title('R&D Spend vs Profit')
plt.xlabel('R&D Spend')
plt.ylabel('Profit')
plt.grid(True)
plt.savefig(os.path.join(output_dir, 'RDSpend_Profit.png'))
# plt.show()

# ## Task 2: Administration Expenses vs Profit (Scatter Plot)
# A scatter plot showing the relationship between administration expenses and profit.

plt.figure(figsize=(10, 6))
plt.scatter(data['Administration'], data['Profit'], color='red')
plt.title('Administration Expenses vs Profit')
plt.xlabel('Administration')
plt.ylabel('Profit')
plt.grid(True)
plt.savefig(os.path.join(output_dir, 'AdminSpend_Profit.png'))
# plt.show()

# ## Task 3: Average Profit by State (Bar Chart)
# A bar chart comparing the average profits of startups across different states.


# Write the code here

avg_profit = data.groupby('State')['Profit'].mean()

plt.figure(figsize=(8, 6))
plt.bar(avg_profit.index, avg_profit.values, color=['r', 'b', 'y'])
plt.title('Average Profits by State')
plt.xlabel('State')
plt.ylabel('Average Profit')
plt.savefig(os.path.join(output_dir, 'state_profit.png'))
# plt.show()



# ## Task 4: Expense Type Comparison (Boxplot): A box plot comparing the distribution of R&D, administration, and marketing expenditures.

# In[14]:


# Calculate average profit by state
avg_profit_by_state = data.groupby('State')['Profit'].mean()

print("Average Profits by State:")
print(avg_profit_by_state)

# Bar chart
plt.figure(figsize=(8, 6))
plt.bar(avg_profit_by_state.index, avg_profit_by_state.values, color=['r', 'b', 'y'])
plt.title('Average Profit by State')
plt.xlabel('State')
plt.ylabel('Average Profit')
# plt.show() # Duplicate plot in script, skipping second save or overwriting

# ## Task 4: Expense Type Comparison (Boxplot)
# A box plot comparing the distribution of R&D, administration, and marketing expenditures.

expense_columns = ['R&D Spend', 'Administration', 'Marketing Spend']
expense_data = data[expense_columns]

plt.figure(figsize=(10, 7))
plt.boxplot(expense_data.values, tick_labels=expense_columns, patch_artist=True)
plt.title('Distribution Comparison of Expense Types')
plt.ylabel('Expenditure Amount')
plt.savefig(os.path.join(output_dir, 'Expense_Type.png'))
# plt.show()




