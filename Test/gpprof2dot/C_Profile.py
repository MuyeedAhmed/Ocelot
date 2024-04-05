import cProfile
import pstats

import numpy as np


from sklearn.cluster import AffinityPropagation

def main():
    X = np.random.rand(10000, 2)
    clustering = AffinityPropagation().fit(X)
    pass

if __name__ == "__main__":
    profiler = cProfile.Profile()
    profiler.enable()
    main()  # Call your main function or the entry point of your application
    profiler.disable()
    stats = pstats.Stats(profiler).sort_stats('cumulative')
    stats.dump_stats('profile.prof')  # Save the profiling data to a file

