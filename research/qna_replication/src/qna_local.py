"""Faithful local QNA operator transcription from Goncalves (2015), Tables 1-2.

Basis order is lexicographic: 000, 001, ..., 111. Matrix columns are input
basis states and rows are output basis states. No market-data mapping is made.
"""
from __future__ import annotations
import numpy as np

BASIS = tuple(f"{i:03b}" for i in range(8))

# Each entry: (output basis index, coefficient type). 's' = sin(phi),
# 'ic' = 1j*cos(phi). Literal transcription of Table 1.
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

# Table 2: output amplitude -> two contributing input amplitudes.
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
    """Return the 8x8 operator using Table 1 (columns are input states)."""
    u = np.zeros((8, 8), dtype=np.complex128)
    for input_state, transitions in TABLE1.items():
        col = BASIS.index(input_state)
        for output_state, kind in transitions:
            u[BASIS.index(output_state), col] += _coeff(kind, phi)
    return u


def apply_table1(amplitudes: np.ndarray, phi: float) -> np.ndarray:
    """Apply the local operator through Table 1 basis-state transitions."""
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
    """Apply the local update through the eight explicit Table 2 equations."""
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
