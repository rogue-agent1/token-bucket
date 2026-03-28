#!/usr/bin/env python3
"""Token bucket rate limiter."""
import sys,time
class TokenBucket:
    def __init__(self,rate,capacity):
        self.rate=rate;self.capacity=capacity;self.tokens=capacity;self.last=time.monotonic()
    def _refill(self):
        now=time.monotonic();elapsed=now-self.last
        self.tokens=min(self.capacity,self.tokens+elapsed*self.rate)
        self.last=now
    def allow(self,tokens=1):
        self._refill()
        if self.tokens>=tokens: self.tokens-=tokens;return True
        return False
    def wait(self,tokens=1):
        while not self.allow(tokens): time.sleep(0.01)
def main():
    tb=TokenBucket(rate=5,capacity=10)  # 5 tokens/sec, burst of 10
    print("Token bucket: rate=5/sec, capacity=10")
    # Burst
    burst=0
    while tb.allow(): burst+=1
    print(f"Burst: {burst} requests (capacity={tb.capacity})")
    # Steady state
    time.sleep(0.5)  # refill ~2.5 tokens
    steady=0
    while tb.allow(): steady+=1
    print(f"After 0.5s: {steady} more requests")
if __name__=="__main__": main()
