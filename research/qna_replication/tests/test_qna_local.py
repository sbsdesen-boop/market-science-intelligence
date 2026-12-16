import numpy as np
import pytest

from src.qna_local import (
    BASIS, TABLE1, TABLE2, table1_matrix,
    apply_table1, apply_table2, norm2,
)


@pytest.mark.parametrize("phi", [0.0, 0.13, 0.41, np.pi/4, 1.17, np.pi/2])
def test_all_eight_basis_transitions_table1_table2(phi):
    for j, state in enumerate(BASIS):
        basis = np.zeros(8, dtype=complex)
        basis[j] = 1.0
        via_table1 = apply_table1(basis, phi)
        via_table2 = apply_table2(basis, phi)
        assert np.allclose(via_table1, via_table2, atol=1e-13)
        expected = np.zeros(8, dtype=complex)
        for out_state, kind in TABLE1[state]:
            expected[BASIS.index(out_state)] = (
                np.sin(phi) if kind == "s" else 1j*np.cos(phi)
            )
        assert np.allclose(via_table1, expected, atol=1e-13)


@pytest.mark.parametrize("phi", [0.0, 0.13, 0.41, np.pi/4, 1.17, np.pi/2])
def test_unitarity(phi):
    u = table1_matrix(phi)
    assert np.allclose(u.conj().T @ u, np.eye(8), atol=1e-12)
    assert np.allclose(u @ u.conj().T, np.eye(8), atol=1e-12)


@pytest.mark.parametrize("phi", [0.13, 0.41, np.pi/4, 1.17])
def test_norm_preservation_random_normalized_states(phi):
    rng = np.random.default_rng(20261216)
    for _ in range(500):
        z = rng.normal(size=8) + 1j*rng.normal(size=8)
        z = z / np.sqrt(norm2(z))
        out = apply_table1(z, phi)
        assert np.isclose(norm2(out), 1.0, atol=1e-12)
        assert np.allclose(out, apply_table2(z, phi), atol=1e-12)


def test_table_domains_are_complete():
    assert tuple(TABLE1) == BASIS
    assert tuple(TABLE2) == BASIS
    assert all(len(TABLE1[s]) == 2 for s in BASIS)
    assert all(len(TABLE2[s]) == 2 for s in BASIS)


def test_gate_composition_matches_table1_matrix():
    from src.qna_local import composed_gate_matrix, gate_l1, gate_l2, gate_l3
    for phi in [0.0, 0.13, 0.41, np.pi/4, 1.17, np.pi/2]:
        derived = gate_l3() @ gate_l2() @ gate_l1(phi)
        assert np.allclose(derived, table1_matrix(phi), atol=1e-13)
        assert np.allclose(composed_gate_matrix(phi), table1_matrix(phi), atol=1e-13)


def test_each_gate_is_unitary():
    from src.qna_local import gate_l1, gate_l2, gate_l3
    for phi in [0.13, 0.41, np.pi/4, 1.17]:
        for gate in [gate_l1(phi), gate_l2(), gate_l3()]:
            assert np.allclose(gate.conj().T @ gate, np.eye(8), atol=1e-12)
