import numpy as np
from src.qna_simulator import table1_matrix, initial_local_state, local_state_probabilities, simulate

def test_operator_unitary_grid():
    for phi in [0, .13, .41, np.pi/4, 1.17, np.pi/2]:
        u = table1_matrix(phi)
        assert np.allclose(u.conj().T @ u, np.eye(8), atol=1e-12)

def test_haar_product_state_normalized():
    rng = np.random.default_rng(20261216)
    for _ in range(100):
        psi = initial_local_state(rng)
        assert np.isclose(np.vdot(psi, psi).real, 1.0, atol=1e-12)
        p0, p1 = local_state_probabilities(psi)
        assert np.isclose(p0+p1, 1.0, atol=1e-12)

def test_seed_reproducibility():
    a = simulate(7, n_components=4, steps=30, discard=5, sin2_phi=.6)
    b = simulate(7, n_components=4, steps=30, discard=5, sin2_phi=.6)
    assert np.array_equal(a["returns"], b["returns"])

def test_noisy_and_expectation_modes():
    a = simulate(8, n_components=4, steps=30, discard=5, sin2_phi=None, beta=2.)
    b = simulate(8, n_components=4, steps=30, discard=5, sin2_phi=.6, output_mode="expectation")
    assert np.isfinite(a["returns"]).all() and np.isfinite(b["returns"]).all()

def test_simulator_operator_matches_m1_transcription():
    from src.qna_local import table1_matrix as m1
    for phi in [0, .13, .41, np.pi/4, 1.17, np.pi/2]:
        assert np.allclose(table1_matrix(phi), m1(phi), atol=1e-12)
