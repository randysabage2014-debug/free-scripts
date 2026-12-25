"""1,000 trading bots that only flip coins. Hire the best one. Watch what happens.
Comment COIN giveaway - StopLossBot. Python 3, no installs."""
import random
SEED, BOTS, DAYS = 7, 1_000, 20

def season(rng):
    audition = [sum(rng.random() < .5 for _ in range(DAYS)) for _ in range(BOTS)]
    star = max(range(BOTS), key=audition.__getitem__)       # first bot with top score
    job = [sum(rng.random() < .5 for _ in range(DAYS)) for _ in range(BOTS)]
    return audition, star, job

if __name__ == "__main__":
    rng = random.Random(SEED)
    a, s, j = season(rng)
    print(f"seed {SEED} | {BOTS:,} coin-flip bots | {DAYS} days each")
    print(f"audition winner : bot #{s+1}, {a[s]}/{DAYS} days right ({a[s]/DAYS:.0%})")
    print(f"bots with {a[s]}/{DAYS} : {a.count(a[s])}")
    print(f"after hiring    : bot #{s+1}, {j[s]}/{DAYS} days right ({j[s]/DAYS:.0%})")
    print(f"bots that beat it on the job: {sum(x > j[s] for x in j)}")
    A = J = 0
    for _ in range(300):
        a, s, j = season(rng); A += a[s]; J += j[s]
    print(f"300 more talent shows: winners average {A/300/DAYS:.0%} in auditions, {J/300/DAYS:.0%} on the job")
