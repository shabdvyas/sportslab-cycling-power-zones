"""Cycling FTP zones, normalised power and TSS."""
import math, random

ZONES = [("Z1 Recovery", 0, 0.55), ("Z2 Endurance", 0.55, 0.75),
         ("Z3 Tempo", 0.75, 0.90), ("Z4 Threshold", 0.90, 1.05),
         ("Z5 VO2max", 1.05, 1.20), ("Z6 Anaerobic", 1.20, 1.50),
         ("Z7 Neuromuscular", 1.50, 9.99)]

def zone_table(ftp):
    return [(name, round(ftp*lo), round(ftp*hi) if hi < 9 else None)
            for name, lo, hi in ZONES]

def normalised_power(samples):
    """samples: watts each second. NP = (mean of 30s rolling avg^4)^1/4."""
    if len(samples) < 30:
        return sum(samples) / len(samples)
    rolling, window = [], sum(samples[:30])
    rolling.append(window / 30)
    for i in range(30, len(samples)):
        window += samples[i] - samples[i - 30]
        rolling.append(window / 30)
    return (sum(r ** 4 for r in rolling) / len(rolling)) ** 0.25

def tss(np_watts, ftp, seconds):
    intensity = np_watts / ftp
    return (seconds * np_watts * intensity) / (ftp * 3600) * 100, intensity

if __name__ == "__main__":
    ftp = 250
    print(f"Power zones for FTP {ftp} W:")
    for name, lo, hi in zone_table(ftp):
        print(f"  {name:<18} {lo} - {hi if hi else 'max'} W")
    rng = random.Random(3)
    ride = [max(0, 190 + 70 * math.sin(i / 240) + rng.gauss(0, 25))
            for i in range(3600)]  # 1 hour variable ride
    np_w = normalised_power(ride)
    score, intensity = tss(np_w, ftp, len(ride))
    print(f"\n1h ride: avg {sum(ride)/len(ride):.0f} W, NP {np_w:.0f} W, "
          f"IF {intensity:.2f}, TSS {score:.0f}")
