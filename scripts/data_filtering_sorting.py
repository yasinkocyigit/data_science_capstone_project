#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import numpy as np


# In[3]:


data = pd.read_csv('data/country.csv')
data


# ## Dataset Description: country.csv
# This table contains a range of demographic, economic, and geographic data for various countries.
# Each row represents a country, and the columns show different attributes for each country.
#
# Country: Name of the country.
# Region: The region where the country is located (e.g., Asia, Eastern Europe).
# Population: Total population of the country.
# Area (sq. mi.): Area of the country in square miles.
# Pop. Density (per sq. mi.): Population density (persons per square mile).
# Coastline (coast/area ratio): Ratio of coastline length to the total area of the country.
# Net migration: Net migration rate (ratio of immigrants entering or leaving the country).
# Infant mortality (per 1000 births): Infant mortality rate (per 1000 births).
# GDP ($ per capita): Gross Domestic Product per capita (in USD).
# Literacy (%): Literacy rate.
# Phones (per 1000): Number of phones per 1000 people.
# Arable (%): Percentage of arable land.
# Crops (%): Percentage of land used for crops.
# Other (%): Percentage of other land use.
# Climate: Climate category of the country (shown as a numeric value).
# Birthrate: Birth rate.
# Deathrate: Death rate.
# Agriculture: Share of the agricultural sector in the economy.
# Industry: Share of the industrial sector in the economy.
# Service: Share of the service sector in the economy.

# ## Task 1: Sort Countries by Population in Descending Order

# In[4]:


# Write the code for sorting countries by population in descending order here


sorted_population = data.sort_values(by='Population', ascending=False)
print("Countries sorted by population in descending order...")
print(sorted_population[['Country', 'Population']].reset_index(drop=True))
print("\n" + "-"*50 + "\n")

# ## Task 2: Sort Countries by GDP per Capita in Ascending Order

sorted_gdp = data.sort_values(by='GDP ($ per capita)', ascending=True)
print("Countries sorted by GDP per capita in ascending order...")
print(sorted_gdp[['Country', 'GDP ($ per capita)']].reset_index(drop=True))
print("\n" + "-"*50 + "\n")

# ## Task 3: Select Countries with Population Over 10 Million

population_over_10m = data[data['Population'] > 10000000]
print("Countries with population over 10 million...")
print(population_over_10m[['Country', 'Population']].reset_index(drop=True))
print("\n" + "-"*50 + "\n")

# ## Task 4: Top 5 Countries by Literacy Rate

top_5_literacy = data.sort_values(by='Literacy (%)', ascending=False).head(5)
print("Top 5 countries by highest literacy rate...")
print(top_5_literacy[['Country', 'Literacy (%)']].reset_index(drop=True))
print("\n" + "-"*50 + "\n")






# ## Task 5: Filter Countries with GDP per Capita Over 10,000

gdp_10k = data[data['GDP ($ per capita)'] > 10000]
print("Countries with GDP per capita > 10,000...")
print(gdp_10k[['Country', 'GDP ($ per capita)']].reset_index(drop=True))
print("\n" + "-"*50 + "\n")

# ## Task 6: Top 10 Countries by Population Density

top_10_pop_den = data.sort_values(by='Pop. Density (per sq. mi.)', ascending=False)
print("Top 10 countries by highest population density...")
print(top_10_pop_den[['Country', 'Pop. Density (per sq. mi.)']].head(10).reset_index(drop=True))


