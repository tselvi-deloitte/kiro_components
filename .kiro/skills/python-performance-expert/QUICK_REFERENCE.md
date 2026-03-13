# Python Performance Quick Reference

## Profiling Commands

```bash
# CPU profiling
python -m cProfile -s cumulative script.py

# Memory profiling (requires: pip install memory-profiler)
python -m memory_profiler script.py

# Line profiling (requires: pip install line_profiler)
kernprof -l -v script.py

# Production profiling (requires: pip install py-spy)
py-spy record -o profile.svg -- python script.py
```

## Performance Comparison Snippets

### String Operations
```python
# ❌ O(n²) - 1000 items: ~50ms
s = ""
for i in range(1000):
    s += str(i)

# ✅ O(n) - 1000 items: <1ms
s = "".join(str(i) for i in range(1000))
```

### List vs Set Lookup
```python
# ❌ O(n) - 1M items: ~50ms
if item in large_list:
    pass

# ✅ O(1) - 1M items: <1µs
if item in large_set:
    pass
```

### List Comprehension vs Loop
```python
# ❌ Slower
result = []
for x in range(1000):
    result.append(x ** 2)

# ✅ Faster
result = [x ** 2 for x in range(1000)]
```

### Async I/O
```python
# ❌ Sequential - 10 requests: ~10 seconds
for url in urls:
    response = requests.get(url)

# ✅ Concurrent - 10 requests: ~1 second
await asyncio.gather(*[fetch(url) for url in urls])
```

## Data Structure Selection

| Use Case | Best Choice | Why |
|----------|------------|-----|
| Membership testing | `set` | O(1) lookup |
| Ordered unique items | `set` | O(1) operations |
| Queue operations | `deque` | O(1) append/pop |
| Key-value pairs | `dict` | O(1) lookup |
| Numeric arrays | `array` or `numpy` | Memory efficient |
| Frequent defaults | `defaultdict` | Avoids key checks |
| Sorted data | `bisect` | O(log n) search |

## Caching Strategies

```python
# Simple memoization
from functools import lru_cache

@lru_cache(maxsize=128)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# TTL cache (requires: pip install cachetools)
from cachetools import TTLCache

cache = TTLCache(maxsize=100, ttl=300)

# Manual caching
_cache = {}
def cached_function(key):
    if key not in _cache:
        _cache[key] = expensive_operation(key)
    return _cache[key]
```

## Algorithm Complexity Reference

| Operation | Time | Space |
|-----------|------|-------|
| List append | O(1) | O(1) |
| List insert | O(n) | O(1) |
| List search | O(n) | O(1) |
| Set add | O(1) | O(1) |
| Set search | O(1) | O(1) |
| Dict lookup | O(1) | O(1) |
| Sort | O(n log n) | O(n) |
| Binary search | O(log n) | O(1) |

## Common Bottlenecks

1. **I/O Operations** - Use async/await or threading
2. **Database Queries** - Use batch queries, indexes, caching
3. **String Operations** - Use join() instead of concatenation
4. **List Operations** - Use set for membership, deque for queues
5. **Memory Usage** - Use generators, streaming, chunking
6. **CPU Bound** - Use NumPy, Cython, or PyPy
7. **Synchronous Code** - Convert to async where possible

## Performance Targets

- **API Latency**: p95 < 100ms
- **Database Query**: < 50ms
- **Memory**: < 500MB typical
- **CPU**: < 80% under load
- **Startup**: < 5 seconds

## Tools Installation

```bash
# Essential profiling tools
pip install memory-profiler line-profiler py-spy

# Benchmarking
pip install pytest-benchmark airspeed-velocity

# Optimization
pip install numpy cython numba

# Analysis
pip install scalene flamegraph
```

## When to Optimize

✅ **DO optimize:**
- Hot paths (called frequently)
- Bottlenecks (identified by profiling)
- I/O operations
- Algorithms with poor complexity

❌ **DON'T optimize:**
- Premature optimization
- Code that's not a bottleneck
- At the cost of readability
- Without profiling first

## Remember

> "Premature optimization is the root of all evil." - Donald Knuth

Always profile first, then optimize the actual bottlenecks.
