import numpy as np
import pandas as pd
import statsmodels.api as sm

data = {
    'Feature1': [2, 3, 5, 7, 9, 11, 13, 15, 17, 19],
    'Feature2': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'Target':   [0, 0, 0, 0, 1, 1, 1, 1, 1, 1]
}
df = pd.DataFrame(data)
X = df[['Feature1', 'Feature2']]
y = df['Target']
X = sm.add_constant(X)

model = sm.Logit(y, X)
result = model.fit()


print(result.summary())
