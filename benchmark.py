
import time
import tracemalloc
from src.audit_engine import run_audit

ITERATIONS = 100
latencies = []

tracemalloc.start()

for _ in range(ITERATIONS):
    start = time.perf_counter()
    results = run_audit()
    end = time.perf_counter()
    latencies.append((end - start) * 1000)

current_memory, peak_memory = tracemalloc.get_traced_memory()
tracemalloc.stop()

latencies.sort()

def percentile(values, p):
    index = int((p / 100) * (len(values) - 1))
    return values[index]

total_time = sum(latencies) / 1000
total_conversations = len(results) * ITERATIONS

print("\n========== PERFORMANCE BENCHMARK ==========")
print("Iterations:", ITERATIONS)
print("Conversations per iteration:", len(results))
print("Total conversations processed:", total_conversations)
print(f"P50 latency: {percentile(latencies, 50):.3f} ms")
print(f"P95 latency: {percentile(latencies, 95):.3f} ms")
print(f"P99 latency: {percentile(latencies, 99):.3f} ms")
print(f"Average latency: {sum(latencies)/len(latencies):.3f} ms")
print(f"Throughput: {total_conversations/total_time:.2f} conversations/second")
print(f"Peak traced memory: {peak_memory/1024:.2f} KB")
print("============================================")

