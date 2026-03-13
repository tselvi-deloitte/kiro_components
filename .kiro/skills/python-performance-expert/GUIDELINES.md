# Python Performance Optimization Guidelines

## Performance Profiling Workflow

### Step 1: Identify the Bottleneck
```bash
# CPU profiling
python -m cProfile -s cumulative script.py

# Memory profiling
python -m memory_profiler script.py

# Line-by-line profiling
kernprof -l -v script.py
```

### Step 2: Measure Baseline
- Record current performance metrics
- Document test conditions (hardware, data size, etc.)
- Establish reproducible test cases

### Step 3: Optimize
- Apply targeted optimizations
- Re-profile after each change
- Verify improvements with benchmarks

### Step 4: Validate
- Ensure correctness is maintained
- Check for regressions
- Document changes and improvements

## Common Optimization Patterns

### 1. Caching & Memoization
```python
from functools import lru_cache

@lru_cache(maxsize=128)
def expensive_function(x):
    return x ** 2
```

### 2. Async/Await for I/O
```python
import asyncio

async def fetch_data(url):
    # Non-blocking I/O operation
    pass

# Run multiple concurrent operations
asyncio.run(asyncio.gather(*tasks))
```

### 3. Generator Expressions
```python
# Instead of list comprehension for large datasets
result = (x ** 2 for x in range(1000000))
```

### 4. NumPy Vectorization
```python
import numpy as np

# Vectorized operations are 10-100x faster
result = np.array([1, 2, 3]) * 2
```

### 5. Data Structure Selection
- Use `set` for membership testing (O(1) vs O(n))
- Use `deque` for queue operations (O(1) vs O(n))
- Use `defaultdict` to avoid key checks
- Use `array` for homogeneous numeric data

## Anti-Patterns to Avoid

### 1. String Concatenation in Loops
```python
# ❌ Slow
result = ""
for item in items:
    result += str(item)

# ✅ Fast
result = "".join(str(item) for item in items)
```

### 2. Repeated List Lookups
```python
# ❌ Slow - O(n) lookup each time
if item in large_list:
    pass

# ✅ Fast - O(1) lookup
if item in large_set:
    pass
```

### 3. Blocking Operations in Async Code
```python
# ❌ Blocks entire event loop
async def bad():
    time.sleep(1)  # Blocks!

# ✅ Non-blocking
async def good():
    await asyncio.sleep(1)
```

### 4. N+1 Query Problem
```python
# ❌ Slow - queries in loop
for user in users:
    posts = db.query(Post).filter(Post.user_id == user.id)

# ✅ Fast - single query with join
posts = db.query(Post).filter(Post.user_id.in_([u.id for u in users]))
```

## Benchmarking Best Practices

### Setup
```python
import timeit
import statistics

def benchmark(func, *args, iterations=1000):
    times = timeit.repeat(
        lambda: func(*args),
        number=iterations,
        repeat=5
    )
    return {
        'min': min(times),
        'max': max(times),
        'mean': statistics.mean(times),
        'stdev': statistics.stdev(times)
    }
```

### Execution
- Run multiple iterations to reduce noise
- Warm up the code (JIT compilation, cache priming)
- Disable garbage collection during benchmarks
- Test with realistic data sizes

## Code Review Checklist

- [ ] Are there unnecessary loops or iterations?
- [ ] Is the correct data structure being used?
- [ ] Are there blocking operations in async code?
- [ ] Is caching used where appropriate?
- [ ] Are there N+1 query patterns?
- [ ] Is memory being used efficiently?
- [ ] Are there string concatenations in loops?
- [ ] Is the algorithm complexity appropriate?
- [ ] Are there premature optimizations?
- [ ] Is the code still readable and maintainable?

## Tools & Libraries

### Profiling
- `cProfile` - Built-in CPU profiler
- `memory_profiler` - Memory usage analysis
- `py-spy` - Sampling profiler (production-safe)
- `scalene` - CPU, GPU, and memory profiler

### Benchmarking
- `timeit` - Built-in timing
- `pytest-benchmark` - Benchmark plugin
- `airspeed-velocity` - Continuous benchmarking

### Optimization
- `NumPy` - Vectorized operations
- `Cython` - C-level performance
- `PyPy` - Alternative Python implementation
- `Numba` - JIT compilation for numerical code

## Performance Targets

- API response time: < 100ms (p95)
- Database queries: < 50ms
- Memory usage: < 500MB for typical workloads
- CPU utilization: < 80% under normal load
- Startup time: < 5 seconds

## Documentation Standards

When optimizing code, document:
1. **Baseline metrics** - Before optimization
2. **Optimization technique** - What was changed
3. **New metrics** - After optimization
4. **Trade-offs** - Any complexity or readability impact
5. **Conditions** - When this optimization applies
