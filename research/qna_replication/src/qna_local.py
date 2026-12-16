"""Faithful local QNA operator transcription from Goncalves (2015), Tables 1-2.

Basis order is lexicographic: 000, 001, ..., 111. Matrix columns are input
basis states and rows are output basis states. No market-data mapping is made.
"""
from __future__ import annotations
import numpy as np

BASIS = tuple(f"{i:03b}" for i in range(8))

TABLE1 = {
    "000": (("000", "s"), ("111", "ic")),
    "001": (("010", "ic"), ("101", "s")),
    "010": (("011", "s"), ("100", "ic")),
    "011": (("001", "ic"), ("110", "s")),
    "100": (("000", "ic"), ("111", "s")),
    "101": (("010", "s"), ("101", "ic")),
    "110": (("011", "ic"), ("100", "s")),
    "111": (("001", "s"), ("110", "ic")),
}

TABLE2 = {
    "000": (("000", "s"), ("100", "ic")),
    "001": (("011", "ic"), ("111", "s")),
    "010": (("001", "ic"), ("101", "s")),
    "011": (("010", "s"), ("110", "ic")),
    "100": (("010", "ic"), ("110", "s")),
    "101": (("001", "s"), ("101", "ic")),
    "110": (("011", "s"), ("111", "ic")),
    "111": (("000", "ic"), ("100", "s")),
}


def _coeff(kind: str, phi: float) -> complex:
    if kind == "s":
        return complex(np.sin(phi))
    if kind == "ic":
        return 1j * np.cos(phi)
    raise ValueError(f"Unknown coefficient kind: {kind}")


def table1_matrix(phi: float) -> np.ndarray:
    u = np.zeros((8, 8), dtype=np.complex128)
    for input_state, transitions in TABLE1.items():
        col = BASIS.index(input_state)
        for output_state, kind in transitions:
            u[BASIS.index(output_state), col] += _coeff(kind, phi)
    return u


def apply_table1(amplitudes: np.ndarray, phi: float) -> np.ndarray:
    a = np.asarray(amplitudes, dtype=np.complex128)
    if a.shape != (8,):
        raise ValueError("amplitudes must have shape (8,)")
    out = np.zeros(8, dtype=np.complex128)
    for input_state, transitions in TABLE1.items():
        amp = a[BASIS.index(input_state)]
        for output_state, kind in transitions:
            out[BASIS.index(output_state)] += _coeff(kind, phi) * amp
    return out


def apply_table2(amplitudes: np.ndarray, phi: float) -> np.ndarray:
    a = np.asarray(amplitudes, dtype=np.complex128)
    if a.shape != (8,):
        raise ValueError("amplitudes must have shape (8,)")
    out = np.zeros(8, dtype=np.complex128)
    for output_state, terms in TABLE2.items():
        for input_state, kind in terms:
            out[BASIS.index(output_state)] += _coeff(kind, phi) * a[BASIS.index(input_state)]
    return out


def norm2(amplitudes: np.ndarray) -> float:
    a = np.asarray(amplitudes, dtype=np.complex128)
    return float(np.vdot(a, a).real)


def gate_l1(phi: float) -> np.ndarray:
    """First link L1 from Eqs. (52)-(53)."""
    g = np.zeros((8, 8), dtype=np.complex128)
    s, ic = np.sin(phi), 1j*np.cos(phi)
    for state in BASIS:
        i = BASIS.index(state)
        n1, n2, n3 = map(int, state)
        flipped = f"{1-n1}{n2}{n3}"
        if n3 == 0:
            g[i, i] = s
            g[BASIS.index(flipped), i] = ic
        else:
            g[i, i] = ic
            g[BASIS.index(flipped), i] = s
    return g


def gate_l2() -> np.ndarray:
    """Second link L2 from Eqs. (62)-(63): flip n2 iff n1 != n3."""
    g = np.zeros((8, 8), dtype=np.complex128)
    for state in BASIS:
        n1, n2, n3 = map(int, state)
        output = f"{n1}{1-n2 if n1 != n3 else n2}{n3}"
        g[BASIS.index(output), BASIS.index(state)] = 1.0
    return g


def gate_l3() -> np.ndarray:
    """Third link L3 from Eqs. (69)-(70): flip n3 iff n2 == 1."""
    g = np.zeros((8, 8), dtype=np.complex128)
    for state in BASIS:
        n1, n2, n3 = map(int, state)
        output = f"{n1}{n2}{1-n3 if n2 == 1 else n3}"
        g[BASIS.index(output), BASIS.index(state)] = 1.0
    return g


def composed_gate_matrix(phi: float) -> np.ndarray:
    """Compose source order L3 L2 L1, independently of Tables 1-2."""
    return gate_l3() @ gate_l2() @ gate_l1(phi)
