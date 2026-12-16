# QNA synthetic replication — interim results v0.1

**Source:** Gonçalves (2015), arXiv:1508.06586v1, pp. 18–34; Eqs. 40–45, 71–82, 90–95; Tables 3–7; Figures 1–3.
**Scope:** synthetic reproduction only. No crypto data, forecasting, trading, or OKX bot changes.

## Implementation contract and unresolved source ambiguity

- Each local component is an eight-amplitude state in lexicographic basis order 000…111; Table 2 is applied each step.
- The N volatility components use v0 for final bit 0 and v1=2-v0 for final bit 1; the final polarization component maps final bit 0/1 to -1/+1. Return eigenvalues are the product divided by lambda (Eqs. 78–80).
- Initial preparation: the paper says a randomly chosen U(2) gate is applied to each neuron, uniformly over U(2), but does not specify the sampling algorithm. This implementation uses independent Haar-uniform U(2)|0> states, sampled by normalized iid complex Gaussian vectors. This is a defensible interpretation, not proof of the author's exact code.
- Eq. 82 defines an expected-return observable and the Born probabilities. The paper does not explicitly say whether plotted returns are conditional expectations or sampled eigenvalue realizations. Both modes are implemented. The sampled-eigenvalue mode gives the figure's visible jump scale and reproduces the broad kurtosis patterns more closely; treat this as the primary interpretation, not a source-confirmed fact.
- Fisher excess kurtosis uses SciPy's Fisher=True, bias=True convention; Jarque–Bera uses SciPy's standard statistic/p-value. Paper's exact software/convention is not specified.
- The paper's random seeds are unavailable. Reported values are therefore not expected to match cell-for-cell.

## Validation

- Simulator tests: 5 passed, including an entry-by-entry cross-check against the M1 Table 1 matrix for six phi values.
- Each generated local initial state is normalized; the local operator is unitary over six tested phi values.
- Fixed-phi and noisy-gate runs are deterministic for a fixed seed.
- For v0=.87, sin²(phi)=.6, 20 components, 5,000 retained observations, 10 seeds (20261216–20261225): median Fisher excess kurtosis 0.339; q10 0.036; q90 0.530; range -0.157…0.870. Median JB p-value 2.40e-10 (q90 0.0695). The paper's single-run Table 4 cell (kurtosis 0.1746, p=.0425) lies within the observed seed variability; it is not the multi-seed median.
- Table 3 qualitative pattern reproduced over five seeds per cell: very heavy tails for v0=.4–.6, decline around .7–.8, and platykurtic outcomes near v0=.9. Median kurtosis ranges across sin²(phi)=.4/.5/.6: v0=.4 784/879/1448; .5 505/517/810; .6 233/218/239; .7 70/56/65; .8 8.5/7.2/8.9; .9 -.91/-.91/-.89.
- Table 5, five seeds per cell, v0=.87: median Fisher kurtosis for sin²(phi)=.1… .9 is 0.126, 0.208, 0.226, 0.227, 0.134, 0.305, 0.328, 0.232, 0.322. Seed dispersion is substantial.
- Table 6, five seeds per cell: with beta=.01, median kurtosis for v0=.86… .90 is .829, .207, -.259, -.628, -.924; with beta=2 it is 1.421, .622, -.010, -.494, -.866. Broad transition agrees with the paper.
- Table 7, five seeds per cell: for beta=.01, median kurtosis at N+1=10/20/30/40/50 is -1.280, -.259, 1.588, 4.628, 6.675; for beta=2 it is -1.358, -.010, 2.124, 3.367, 7.540. The component-count tail-risk effect is reproduced qualitatively, but magnitudes differ from the paper's single examples.
- Figures 1–3 have been regenerated for seed 20261216 using sampled returns. They show the expected qualitative contrast: high turbulence at v0=.7, a narrow band at v0=.9 for 20 components, and renewed jumps/clustering at 80 components with beta=2.

## Interpretation

The synthetic model reproduces the broad qualitative effects claimed in the paper: lower v0 and more components can produce heavier tails; v0 near .9 suppresses turbulence in the 20-component setting; noisy gates do not remove the component-count effect. Exact numeric replication is not established. The gap between single-seed published values and multi-seed distributions reinforces the paper's own warning that Gaussian approximation is not robust across simulations.

**Status:** M3 preliminary PASS for qualitative mechanism; exact reproduction remains PARTIAL because initialization, plotted-return extraction, and statistical conventions are under-specified. M4 real-market preregistration remains blocked until the full reproduction audit and independent red-team review are complete.
