import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("data-2.csv", encoding="latin1")

x = df["no2"].dropna().values

r = 102303330  

ar = 0.05 * (r % 7)
br = 0.3 * ((r % 5) + 1)

print("ar =", ar)
print("br =", br)

z = x + ar * np.sin(br * x)

mu = np.mean(z)
sigma2 = np.var(z)

lam = 1 / (2 * sigma2)
c = 1 / np.sqrt(2 * np.pi * sigma2)

print("\nEstimated Parameters:")
print("mu =", mu)
print("lambda =", lam)
print("c =", c)

plt.figure(figsize=(8,5))

plt.hist(z, bins=40, density=True, alpha=0.6, label="Transformed Data")

z_vals = np.linspace(np.min(z), np.max(z), 400)
p_hat = c * np.exp(-lam * (z_vals - mu)**2)

plt.plot(z_vals, p_hat, linewidth=2, label="Learned PDF")

plt.xlabel("z")
plt.ylabel("Probability Density")
plt.title("PDF Learning using Transformed NO2")
plt.legend()
plt.grid(True)
plt.show()