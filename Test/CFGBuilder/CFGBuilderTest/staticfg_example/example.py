#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Dec  8 11:13:47 2023

@author: muyeedahmed
"""
import numpy as np
from sklearn.cluster import AffinityPropagation


def fib():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

fib_gen = fib()
for _ in range(10):
    next(fib_gen)
    
X = np.array([[1, 2], [1, 4], [1, 0],
           [4, 2], [4, 4], [4, 0]])
# clustering = AffinityPropagation(random_state=5).fit(X)

    
