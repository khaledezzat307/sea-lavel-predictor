import matplotlib.pyplot as plt
import pandas as pd
from scipy.stats import linregress


def draw_plot():
  df = pd.read_csv('epa-sea-level.csv')

  fig, ax = plt.subplots(figsize=(10, 6))
  ax.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])

  # Line 1: All years (1880 to 2050)
  res_all = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
  x_all = pd.Series(range(1880, 2051))
  y_all = res_all.intercept + res_all.slope * x_all
  ax.plot(x_all, y_all, label='Fit: 1880–2050')

  # Line 2: From year 2000 to 2050
  df_2000 = df[df['Year'] >= 2000]
  res_2000 = linregress(df_2000['Year'], df_2000['CSIRO Adjusted Sea Level'])
  x_2000 = pd.Series(range(2000, 2051))
  y_2000 = res_2000.intercept + res_2000.slope * x_2000
  ax.plot(x_2000, y_2000, label='Fit: 2000–2050')

  ax.set_xlabel('Year')
  ax.set_ylabel('Sea Level (inches)')
  ax.set_title('Rise in Sea Level')
  ax.legend()

  plt.savefig('sea_level_plot.png')
  return ax
print(draw_plot())
plt.show()