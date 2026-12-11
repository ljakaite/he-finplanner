"""reproduce.py - regenerate the results reported in the SoftwareX article.

Runs from the bundled parameter cache (DEMO/paper_params.npz), so licensed
HESA source files are NOT needed.  Note: EntropyPOMDP.from_paper() re-runs the
calibration pipeline and, when the HESA files are absent, silently falls back
to synthetic data; use this script (or from_cache) to reproduce the article.

Usage:  python reproduce.py            (about 30 s on a laptop)
"""
import hashlib
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "DEMO"))
import pomdp_core as pc  # noqa: E402

CACHE = os.path.join(HERE, "DEMO", "paper_params.npz")
EXPECTED_SHA256 = "049f17086623f18a12c4c564acdda96b90591f26e222743b5706b2a20c85d56c"


def from_cache(path=CACHE):
    p = dict(np.load(path))
    return pc.EntropyPOMDP(p["T"], p["Omega"], p["R_net"], p["b0"], p.get("T_true"))


def main():
    sha = hashlib.sha256(open(CACHE, "rb").read()).hexdigest()
    print(f"parameter cache sha256: {sha}  ({'OK' if sha == EXPECTED_SHA256 else 'DIFFERENT'})")
    m = from_cache()

    print("\n1) Monte Carlo comparison, 500 paths x 12 years, seed 42")
    print(f"{'strategy':22s} {'mean disc. reward':>18s} {'distress years %':>17s}")
    for name, v in m.run_mc(n_paths=500, seed=42).items():
        print(f"{name:22s} {v['mean_reward']:18.2f} {v['distress_pct']:17.2f}")

    print("\n2) Illustrative example: 'Post-2022 Shock' signal sequence, Unified Framework")
    obs = [0, 0, 1, 1, 2, 2, 2, 2, 3, 3, 3, 2]          # Poor..Strong, as in the app preset
    ep = m.simulate_episode(obs_sequence=obs, rng=np.random.default_rng(42), strategy="unified")
    print(f"{'year':>4s} {'P(Low)':>7s} {'entropy':>8s} {'posture':>12s} {'signal':>9s}")
    for t in range(m.t_horizon):
        b = ep["beliefs"][t]
        print(f"{t + 1:4d} {b[0]:7.3f} {ep['entropies'][t]:8.3f} "
              f"{pc.ACTION_NAMES[ep['actions'][t]]:>12s} {pc.OBS_NAMES[obs[t]]:>9s}")


if __name__ == "__main__":
    main()
