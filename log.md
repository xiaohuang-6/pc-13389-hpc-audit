# Verification Log — PC-13389

- Revision 1: Replaced parameter-only summary with complete per-shard, per-layer entanglement statistics derived directly from `obs` (`E[S_1(t)/ln q]`, `E[S_1(t)/(t ln q)]`, and 2-layer crossing increment `Delta_2 S_1/(2 ln q)` with SEs), exact `S_Page/ln q` and `S_1gate/ln q` checks, and explicit separation of initial transient, pre-saturation linear window, and Page saturation.
- Compared directly against accepted upper bounds `#4805` and `#5523` as well as annealed purity lower bound `v_E^(2)/ln q`.
- Verified `PYTHONDONTWRITEBYTECODE=1 bash verify.sh` byte-identical across 2 runs with `4/4` fail-closed tamper tests rejected.
- Revision 2: Relabeled all tabulated values as finite-time two-layer crossing increments (not asymptotic v_1(q) estimates), added paired-difference SE tests, and corrected the light-cone explanation (t <= L/2 equals infinite chain; downward drift there is finite-time, not open-boundary).
