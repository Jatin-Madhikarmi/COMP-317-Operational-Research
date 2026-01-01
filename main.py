import numpy as np
import matplotlib.pyplot as plt

# 1. Setup constants and ranges
mu_fixed = 10.0   # Fixed service rate for plots 1-4
lam_fixed = 5.0   # Fixed arrival rate for plots 5-8

# Ranges: lambda must be < mu_fixed, and mu must be > lam_fixed
lambdas = np.linspace(0.5, 9.5, 100)
mus = np.linspace(5.5, 15.0, 100)

# 2. Define the formulas for the M/M/1 model
def get_metrics(lam, mu):
    ls = lam / (mu - lam)
    lq = (lam**2) / (mu * (mu - lam))
    ws = 1 / (mu - lam)
    wq = lam / (mu * (mu - lam))
    return ls, lq, ws, wq

# Calculate data for both scenarios
ls_14, lq_14, ws_14, wq_14 = get_metrics(lambdas, mu_fixed)
ls_58, lq_58, ws_58, wq_58 = get_metrics(lam_fixed, mus)

# 3. Create the 8-plot figure (4 rows, 2 columns)
fig, axes = plt.subplots(4, 2, figsize=(12, 16))
plt.subplots_adjust(hspace=0.4, wspace=0.3)

# --- LEFT COLUMN: VARYING LAMBDA (1-4) ---
# Plot 1: lambda vs Ls
axes[0, 0].plot(lambdas, ls_14, color='blue', lw=2)
axes[0, 0].set_title('1. λ vs Ls (Fixed μ=10)')
axes[0, 0].set_ylabel('Customers in System')

# Plot 2: lambda vs Lq
axes[1, 0].plot(lambdas, lq_14, color='cyan', lw=2)
axes[1, 0].set_title('2. λ vs Lq (Fixed μ=10)')
axes[1, 0].set_ylabel('Customers in Queue')

# Plot 3: lambda vs Ws
axes[2, 0].plot(lambdas, ws_14, color='green', lw=2)
axes[2, 0].set_title('3. λ vs Ws (Fixed μ=10)')
axes[2, 0].set_ylabel('Time in System')

# Plot 4: lambda vs Wq
axes[3, 0].plot(lambdas, wq_14, color='lime', lw=2)
axes[3, 0].set_title('4. λ vs Wq (Fixed μ=10)')
axes[3, 0].set_ylabel('Time in Queue')
axes[3, 0].set_xlabel('Arrival Rate (λ)')

# --- RIGHT COLUMN: VARYING MU (5-8) ---
# Plot 5: mu vs Ls
axes[0, 1].plot(mus, ls_58, color='red', lw=2)
axes[0, 1].set_title('5. μ vs Ls (Fixed λ=5)')

# Plot 6: mu vs Lq
axes[1, 1].plot(mus, lq_58, color='orange', lw=2)
axes[1, 1].set_title('6. μ vs Lq (Fixed λ=5)')

# Plot 7: mu vs Ws
axes[2, 1].plot(mus, ws_58, color='purple', lw=2)
axes[2, 1].set_title('7. μ vs Ws (Fixed λ=5)')

# Plot 8: mu vs Wq
axes[3, 1].plot(mus, wq_58, color='magenta', lw=2)
axes[3, 1].set_title('8. μ vs Wq (Fixed λ=5)')
axes[3, 1].set_xlabel('Service Rate (μ)')

plt.tight_layout()
plt.show()