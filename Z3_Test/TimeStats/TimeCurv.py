import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import r2_score

# iterations = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
# times = np.array([0.2742910385131836, 1.7238891124725342, 13.966269969940186, 61.949090003967285, 
#                   216.40746998786926, 566.1729662418365, 960.6280720233917, 1908.1203961372375, 4863.204736948013])

# degree = 3
# coefficients = np.polyfit(iterations, times, degree)
# poly_model = np.poly1d(coefficients)
# predicted_times = poly_model(iterations)
# r2 = r2_score(times, predicted_times)
# iter_200 = 200
# pred_t_200 = poly_model(iter_200)

# plt.scatter(iterations, times)
# plt.plot(np.arange(1, 11), poly_model(np.arange(1, 11)))

# plt.show()

# print(pred_t_200)
# print(r2)


import matplotlib.pyplot as plt

data = {
    "Louise": {
        "iterations": [1, 2, 3, 4, 5, 6, 7, 8, 9],
        "times": [0.32151079177856445, 2.7920024394989014, 4.830079793930054, 27.938934564590454,
                  299.9513804912567, 1110.8172194957733, 2383.608162879944, 7093.905517816544, 
                  19687.400980234146]
    },
    "M1": {
        "iterations": [1, 2, 3, 4, 5, 6, 7, 8, 9],
        "times": [0.2742910385131836, 1.7238891124725342, 13.966269969940186, 61.949090003967285, 
                          216.40746998786926, 566.1729662418365, 960.6280720233917, 1908.1203961372375, 
                          4863.204736948013]
    },
    "Jimmy": {
        "iterations": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        "times": [0.22755002975463867, 2.089864730834961, 3.7312819957733154, 21.233510494232178,
                  235.8376007080078, 957.1685860157013, 2448.9394431114197, 4828.220742702484,
                  17662.825526475906, 29095.09606695175]
    },
    "Thelma": {
        "iterations": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        "times": [0.2393941879272461, 2.021387815475464, 3.5986902713775635, 20.743866205215454,
                  234.47628355026245, 960.1604418754578, 2481.3233511447906, 4864.579020738602,
                  18179.161058425903, 29425.773118257523]
    },
    "2060": {
        "iterations": [1, 2, 3, 4, 5, 6, 7, 8],
        "times": [0.46489977836608887, 2.895548105239868, 6.270624399185181, 50.94416642189026,
                  72.09737992286682, 248.48342299461365, 1418.3128263950348, 2532.501362800598]
        
        }
}

plt.figure(figsize=(10, 6))

for system, values in data.items():
    plt.plot(values["iterations"], values["times"], label=system)

plt.xlabel('Iteration')
plt.ylabel('Time')
plt.legend()
# plt.yscale('log')  
plt.grid(True)
plt.show()
