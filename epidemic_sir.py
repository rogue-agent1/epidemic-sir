#!/usr/bin/env python3
"""SIR epidemic model simulator."""
import sys

def sir_model(S0, I0, R0, beta, gamma, days=100, dt=1.0):
    S, I, R = [float(S0)], [float(I0)], [float(R0)]
    N = S0 + I0 + R0
    for _ in range(days):
        s, i, r = S[-1], I[-1], R[-1]
        dS = -beta * s * i / N * dt
        dI = (beta * s * i / N - gamma * i) * dt
        dR = gamma * i * dt
        S.append(max(0, s + dS)); I.append(max(0, i + dI)); R.append(max(0, r + dR))
    return S, I, R

def r0(beta, gamma): return beta / gamma if gamma > 0 else float("inf")

def peak_infected(S, I, R):
    peak = max(I); day = I.index(peak)
    return {"peak": peak, "day": day, "total_infected": R[-1]}

def main():
    if len(sys.argv) < 2: print("Usage: epidemic_sir.py <demo|test>"); return
    if sys.argv[1] == "test":
        S, I, R = sir_model(999, 1, 0, beta=0.3, gamma=0.1, days=200)
        assert len(S) == 201
        # Conservation: S + I + R = N
        for i in range(len(S)):
            assert abs(S[i] + I[i] + R[i] - 1000) < 1.0
        # Epidemic should peak and decline
        p = peak_infected(S, I, R)
        assert p["peak"] > 1; assert p["day"] > 0 and p["day"] < 200
        assert p["total_infected"] > 500  # R0=3, most get infected
        # R0 calculation
        assert abs(r0(0.3, 0.1) - 3.0) < 0.001
        # No epidemic when R0 < 1
        S2, I2, R2 = sir_model(999, 1, 0, beta=0.05, gamma=0.1, days=200)
        assert max(I2) < 5  # infection dies out
        print("All tests passed!")
    else:
        S, I, R = sir_model(9999, 1, 0, 0.3, 0.1, 300)
        p = peak_infected(S, I, R)
        print(f"R0={r0(0.3, 0.1):.1f}"); print(f"Peak: {p['peak']:.0f} on day {p['day']}")
        print(f"Total infected: {p['total_infected']:.0f}/{S[0]+I[0]+R[0]:.0f}")

if __name__ == "__main__": main()
