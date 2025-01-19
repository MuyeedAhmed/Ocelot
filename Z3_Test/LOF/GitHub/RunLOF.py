from lof import outliers

X = [[-1], [2], [100], [3]]
lof = outliers(2, X)
print(lof)
# for outlier in lof:
#     print(outlier["lof"],outlier["instance"])
