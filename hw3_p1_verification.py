import numpy as np
import matplotlib.pyplot as plt

# Original polynomial
def original(x):
    return (31/32)*x**5 + (5/32)*x**4 - (5/8)*x**3 + (5/4)*x**2 - (5/4)*x + 1/2

# Bernstein evaluation (de Casteljau / MUX recursion)
def bernstein_eval(x, b):
    temp = b.copy()
    n = len(b) - 1
    for r in range(1, n + 1):
        for i in range(n - r + 1):
            temp[i] = x * temp[i+1] + (1 - x) * temp[i]
    return temp[0]

# Correct Bernstein coefficients
b = [1/2, 1/4, 1/8, 1/16, 1/32, 1]

# Sample points
xs = np.linspace(0, 1, 200)
orig_vals = [original(x) for x in xs]
bern_vals = [bernstein_eval(x, b) for x in xs]

# --- Verification ---
print("Verification at sample points:")
for x in [0, 0.25, 0.5, 0.75, 1]:
    o = original(x)
    b_val = bernstein_eval(x, b)
    print(f"x={x:.2f} | original={o:.6f} | bernstein={b_val:.6f} | error={abs(o-b_val):.6e}")

# --- Plot ---
plt.figure()
plt.plot(xs, orig_vals, label="Original Polynomial")
plt.plot(xs, bern_vals, linestyle='--', label="Bernstein Implementation")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("Original vs Bernstein Polynomial")
plt.legend()
plt.show()