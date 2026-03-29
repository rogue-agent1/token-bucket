#!/usr/bin/env python3
"""Token bucket — rate limiter."""
import time, sys

class TokenBucket:
    def __init__(self, rate, capacity):
        self.rate = rate
        self.capacity = capacity
        self.tokens = capacity
        self.last = time.monotonic()
    def _refill(self):
        now = time.monotonic()
        self.tokens = min(self.capacity, self.tokens + self.rate * (now - self.last))
        self.last = now
    def acquire(self, n=1):
        self._refill()
        if self.tokens >= n:
            self.tokens -= n
            return True
        return False
    def wait(self, n=1):
        while not self.acquire(n):
            time.sleep(0.01)

if __name__ == "__main__":
    rate = float(sys.argv[1]) if len(sys.argv) > 1 else 10
    tb = TokenBucket(rate, rate)
    allowed = denied = 0
    start = time.monotonic()
    for i in range(50):
        if tb.acquire():
            allowed += 1
        else:
            denied += 1
        time.sleep(0.05)
    elapsed = time.monotonic() - start
    print(f"Token bucket (rate={rate}/s, burst={rate})")
    print(f"  50 requests in {elapsed:.2f}s: {allowed} allowed, {denied} denied")
    print(f"  Effective rate: {allowed/elapsed:.1f}/s")
