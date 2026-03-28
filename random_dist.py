#!/usr/bin/env python3
"""random_dist - Random distribution generators."""
import argparse, math, random, json

def uniform(a, b, n): return [random.uniform(a, b) for _ in range(n)]
def normal(mu, sigma, n):
    samples = []
    for _ in range(n // 2 + 1):
        u1, u2 = random.random(), random.random()
        z0 = math.sqrt(-2*math.log(u1)) * math.cos(2*math.pi*u2)
        z1 = math.sqrt(-2*math.log(u1)) * math.sin(2*math.pi*u2)
        samples.extend([mu + sigma*z0, mu + sigma*z1])
    return samples[:n]
def exponential(lam, n): return [-math.log(1-random.random())/lam for _ in range(n)]
def poisson(lam, n):
    samples = []
    for _ in range(n):
        L = math.exp(-lam); k = 0; p = 1
        while True:
            k += 1; p *= random.random()
            if p < L: break
        samples.append(k - 1)
    return samples
def binomial(n_trials, p, n): return [sum(1 for _ in range(n_trials) if random.random()<p) for _ in range(n)]

def histogram(values, bins=20):
    mn, mx = min(values), max(values)
    if mn == mx: mn -= 0.5; mx += 0.5
    bin_width = (mx - mn) / bins
    counts = [0] * bins
    for v in values:
        idx = min(int((v - mn) / bin_width), bins - 1)
        counts[idx] += 1
    mx_count = max(counts)
    for i in range(bins):
        lo = mn + i * bin_width
        bar = "█" * int(counts[i] / mx_count * 40) if mx_count else ""
        print(f"  {lo:8.2f} |{bar} {counts[i]}")

def main():
    p = argparse.ArgumentParser(description="Random distributions")
    p.add_argument("dist", choices=["uniform","normal","exponential","poisson","binomial"])
    p.add_argument("-n", "--count", type=int, default=1000)
    p.add_argument("--mu", type=float, default=0)
    p.add_argument("--sigma", type=float, default=1)
    p.add_argument("--lam", type=float, default=1)
    p.add_argument("--trials", type=int, default=10)
    p.add_argument("--prob", type=float, default=0.5)
    p.add_argument("--hist", action="store_true")
    p.add_argument("--json", action="store_true")
    args = p.parse_args()
    fns = {"uniform": lambda: uniform(args.mu-3*args.sigma, args.mu+3*args.sigma, args.count),
           "normal": lambda: normal(args.mu, args.sigma, args.count),
           "exponential": lambda: exponential(args.lam, args.count),
           "poisson": lambda: poisson(args.lam, args.count),
           "binomial": lambda: binomial(args.trials, args.prob, args.count)}
    samples = fns[args.dist]()
    if args.json: print(json.dumps([round(x, 6) for x in samples[:100]]))
    elif args.hist: histogram(samples)
    else:
        from collections import Counter
        m = sum(samples)/len(samples)
        s = math.sqrt(sum((x-m)**2 for x in samples)/(len(samples)-1))
        print(f"Distribution: {args.dist} (n={args.count})")
        print(f"  mean={m:.4f} stdev={s:.4f} min={min(samples):.4f} max={max(samples):.4f}")

if __name__ == "__main__":
    main()
