"""
# Simple tqdm examples and profiling

# Benchmark
for i in range(int(1e8)):
    pass

# Basic demo
import tqdm
for i in tqdm.trange(int(1e8)):
    pass

# Some decorations
import tqdm
for i in tqdm.trange(int(1e8), miniters=int(1e6), ascii=True,
                     desc="cool", dynamic_ncols=True):
    pass

# Nested bars
from tqdm import trange
for i in trange(10):
    for j in trange(int(1e7), leave=False, unit_scale=True):
        pass

# Experimental GUI demo
import tqdm
for i in tqdm.tgrange(int(1e8)):
    pass

# Comparison to https://code.google.com/p/python-progressbar/
try:
    from progressbar.progressbar import ProgressBar
except ImportError:
    pass
else:
    for i in ProgressBar()(range(int(1e8))):
        pass

# Dynamic miniters benchmark
from tqdm import trange
for i in trange(int(1e8), miniters=None, mininterval=0.1, smoothing=0):
    pass

# Fixed miniters benchmark
from tqdm import trange
for i in trange(int(1e8), miniters=4500000, mininterval=0.1, smoothing=0):
    pass
"""

import re
from time import sleep
from timeit import timeit

from tqdm import tqdm, trange


def format_benchmark_result(label, elapsed, iterations=int(1e8)):
    """Format a benchmark result with human-readable rate and timing."""
    rate = iterations / elapsed if elapsed > 0 else 0
    time_str = tqdm.format_interval(elapsed)
    rate_str = tqdm.format_sizeof(rate, suffix='it/s')
    return f'{label}: {time_str} ({rate_str})'


# Simple demo
for _ in trange(16, leave=True):
    sleep(0.1)

# Profiling/overhead tests with formatted output
ITER_COUNT = int(1e8)
stmts = filter(None, re.split(r'\n\s*#.*?\n', __doc__))
results = []
for s in stmts:
    label = s.replace('import tqdm\n', '').strip().split('\n')[0]
    elapsed = timeit(stmt=s, number=1)
    result = format_benchmark_result(label, elapsed, ITER_COUNT)
    results.append(result)
    print(result)

# Summary
print('\n--- Benchmark Summary ---')
for r in results:
    print(r)
