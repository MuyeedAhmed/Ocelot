python -m cProfile -o profile.prof main.py

gprof2dot -f pstats profile.prof | dot -Tpng -o call_graph.png
