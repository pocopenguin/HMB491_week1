import pandas as pd
import matplotlib.pyplot as plt

df_teeth = pd.read_csv("mammal_teeth.csv")

# TODO: load the dataset as pandas dataframe

plt.figure(figsize=(15, 15)) # set figure size
plt.scatter(
    x=df_teeth['Top incisors'],
    y=df_teeth['MAMMAL']
) # set figure x, y axis
plt.xlabel("Number of Top Incisors") 
plt.ylabel("Mammal")
# plt.gca().xaxis.set_visible(False) -> made x-axis and labels invisible

# TODO: change the title name to include your name
plt.title("plot for mammal_teeth dataset - Apostolos Zezos")
plt.savefig("mammal_teeth_scatterplot.png", dpi=150) # save the figure


