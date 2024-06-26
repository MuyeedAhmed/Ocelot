import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import r2_score

# Given data
iterations = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
times = np.array([0.2742910385131836, 1.7238891124725342, 13.966269969940186, 61.949090003967285, 
                  216.40746998786926, 566.1729662418365, 960.6280720233917, 1908.1203961372375, 4863.204736948013])

degree = 3
coefficients = np.polyfit(iterations, times, degree)
poly_model = np.poly1d(coefficients)
predicted_times = poly_model(iterations)
r2 = r2_score(times, predicted_times)
iter_200 = 200
pred_t_200 = poly_model(iter_200)

plt.scatter(iterations, times)
plt.plot(np.arange(1, 11), poly_model(np.arange(1, 11)))

plt.show()

print(pred_t_200)
print(r2)