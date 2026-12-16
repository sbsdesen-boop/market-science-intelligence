"""Synthetic QNA market simulator; Goncalves (2015), Eqs. 40-45, 71-82, 90-95.

The paper says the initial state is prepared by random U(2) gates uniformly
sampled over U(2), but does not specify a sampler. We use independent Haar
U(2)|0> pure states for each of the three qubits at each local component.
Eq. 82 defines an expected-return observable and a Born distribution; because
the paper does not state which is plotted, both output modes are exposed.
"""
from __future__ import annotations
import numpy as np
from scipy.special import expit
from scipy.stats import kurtosis, jarque_bera

BASIS = tuple(f"{i:03b}" for i in range(8))

def table1_matrix(phi: float) -> np.ndarray:
    s, c = np.sin(phi), np.cos(phi)
    transitions = {
        0: ((0, s), (7, 1j*c)), 1: ((2, 1j*c), (5, s)),
        2: ((3, s), (4, 1j*c)), 3: ((1, 1j*c), (6, s)),
        4: ((0, 1j*c), (7, s)), 5: ((2, s), (5, 1j*c)),
        6: ((3, 1j*c), (4, s)), 7: ((1, s), (6, 1j*c)),
    }
    u = np.zeros((8, 8), dtype=np.complex128)
    for col, terms in transitions.items():
        for row, value in terms:
            u[row, col] = value
    return u

def haar_qubit(rng: np.random.Generator) -> np.ndarray:
    z = rng.normal(size=2) + 1j*rng.normal(size=2)
    return z / np.linalg.norm(z)

def initial_local_state(rng: np.random.Generator) -> np.ndarray:
    q = [haar_qubit(rng) for _ in range(3)]
    return np.kron(np.kron(q[0], q[1]), q[2]).astype(np.complex128)

def local_state_probabilities(psi: np.ndarray) -> tuple[float, float]:
    p = np.abs(psi)**2
    return float(p[0::2].sum()), float(p[1::2].sum())

def component_expectations(psi: np.ndarray, v0: float) -> tuple[float, float]:
    p0, p1 = local_state_probabilities(psi)
    return v0*p0 + (2.0-v0)*p1, p1-p0

def _one_path(n_components: int, steps: int, v0: float, lam: float,
              rng: np.random.Generator, sin2_phi: float | None,
              beta: float | None, output_mode: str) -> np.ndarray:
    if not (0.0 < v0 <= 1.0) or lam <= 0 or n_components < 2 or steps < 1:
        raise ValueError("require 0<v0<=1, lambda>0, n_components>=2, steps>=1")
    if (sin2_phi is None) == (beta is None):
        raise ValueError("specify exactly one of sin2_phi or beta")
    if sin2_phi is not None and not (0 <= sin2_phi <= 1):
        raise ValueError("sin2_phi must be in [0,1]")
    if output_mode not in {"sampled", "expectation"}:
        raise ValueError("output_mode must be sampled or expectation")
    states = np.stack([initial_local_state(rng) for _ in range(n_components)])
    returns = np.empty(steps)
    for t in range(steps):
        if beta is None:
            phi = np.full(n_components, np.arcsin(np.sqrt(sin2_phi)))
        else:
            z = rng.normal(size=n_components)
            phi = np.arcsin(np.sqrt(expit(2.0*beta*z)))  # Eqs. 92-94
        old = states
        sn, ic = np.sin(phi)[:, None], (1j*np.cos(phi))[:, None]
        states = np.empty_like(old)
        # Eight amplitude updates, Table 2 / Eq. 73.
        states[:, 0] = sn[:, 0]*old[:, 0] + ic[:, 0]*old[:, 4]
        states[:, 1] = ic[:, 0]*old[:, 3] + sn[:, 0]*old[:, 7]
        states[:, 2] = ic[:, 0]*old[:, 1] + sn[:, 0]*old[:, 5]
        states[:, 3] = sn[:, 0]*old[:, 2] + ic[:, 0]*old[:, 6]
        states[:, 4] = ic[:, 0]*old[:, 2] + sn[:, 0]*old[:, 6]
        states[:, 5] = sn[:, 0]*old[:, 1] + ic[:, 0]*old[:, 5]
        states[:, 6] = sn[:, 0]*old[:, 3] + ic[:, 0]*old[:, 7]
        states[:, 7] = ic[:, 0]*old[:, 0] + sn[:, 0]*old[:, 4]
        if output_mode == "expectation":
            vol = 1.0
            for k in range(n_components-1):
                ev, _ = component_expectations(states[k], v0)
                vol *= ev
            _, pol = component_expectations(states[-1], v0)
            returns[t] = vol*pol/lam
        else:
            # Born sample from |psi_k(s)|^2; eigenvalues depend on final bit only.
            p1 = np.abs(states[:, 1::2])**2
            p1 = p1.sum(axis=1)
            fired = rng.random(n_components) < p1
            returns[t] = np.prod(np.where(fired[:-1], 2.0-v0, v0)) * (1 if fired[-1] else -1) / lam
    return returns

def simulate(seed: int, n_components: int = 20, steps: int = 5100,
             discard: int = 100, v0: float = .87, lam: float = 1000.,
             sin2_phi: float | None = .6, beta: float | None = None,
             output_mode: str = "sampled") -> dict:
    if not 0 <= discard < steps:
        raise ValueError("discard must be in [0, steps)")
    rng = np.random.default_rng(seed)
    full = _one_path(n_components, steps, v0, lam, rng, sin2_phi, beta, output_mode)
    x = full[discard:]
    jb = jarque_bera(x)
    return {"seed": seed, "n_components": n_components, "steps": steps,
            "discard": discard, "sample_n": len(x), "v0": v0, "lambda": lam,
            "sin2_phi": sin2_phi, "beta": beta, "output_mode": output_mode,
            "returns": x, "full_returns": full,
            "fisher_excess_kurtosis": float(kurtosis(x, fisher=True, bias=True)),
            "jb_statistic": float(jb.statistic), "jb_pvalue": float(jb.pvalue),
            "mean": float(x.mean()), "std": float(x.std(ddof=1)),
            "min": float(x.min()), "max": float(x.max())}

def summarize_runs(runs: list[dict]) -> dict:
    keys = ("fisher_excess_kurtosis", "jb_statistic", "jb_pvalue", "mean", "std")
    out = {"n_seeds": len(runs), "seeds": [r["seed"] for r in runs]}
    for key in keys:
        a = np.asarray([r[key] for r in runs], dtype=float)
        out[key] = {"median": float(np.median(a)), "q10": float(np.quantile(a,.1)),
                    "q90": float(np.quantile(a,.9)), "min": float(a.min()), "max": float(a.max())}
    return out
