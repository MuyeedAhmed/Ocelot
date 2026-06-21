import random
import subprocess

def get_random():
    return random.randint(1, 100)

def target_function():
    # Source of nondeterminism
    a = get_random()
    b = 10
    # Propagation
    c = a + b
    # Deterministic variable
    d = b * 5
    # Taint propagates to cmd
    cmd = f"echo {c}"
    # Sink
    subprocess.getoutput(cmd)
