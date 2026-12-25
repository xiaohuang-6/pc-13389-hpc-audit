# PC-13389 Finite-Time Two-Layer Entanglement Increments in Haar Brickwork Circuits

Machine-verified **partial computational result** for Physics Commons problem **`PC-13389`** (*Von Neumann entanglement velocity in finite-dimensional Haar brickwork circuits*), reporting **finite-time two-layer crossing increments** $\Delta_2 S_1(t)/(2\ln q)$ (NOT extrapolated estimates of asymptotic $v_1(q)$) across all **8 shards (`1,024` trajectories, `n = 128` each, `q in {2,3,4,5}`, `L <= 16`)**:
- `q=2` (`L=16`, layers `6,8 ≤ L/2=8` & `10 > L/2`): `0.3752` (`0.3702–0.3792`, max SE `±0.0088`; `< 0.77565` in `#5523`).
- `q=3` (`L=12`, layers `4,6 ≤ L/2=6`): `0.5169` (`0.5111–0.5228`, paired drop `-0.0118 ± 0.0041`, `-2.85σ`).
- `q=4` (`L=10`, single layer `5 ≤ L/2=5`): `0.5901 ± 0.0011` (drop from layer 3: `-0.0191 ± 0.0029`, `-6.48σ`).
- `q=5` (`L=8`, single layer `4 ≤ L/2=4`): `0.6393 ± 0.0011` (drop from layer 2: `-0.0404 ± 0.0029`, `-14.07σ`).
- **Light-cone note:** For `t <= L/2`, half-chain entropy equals the exact infinite-chain value, so downward drift there is a **finite-time** relaxation effect (not an open-boundary artifact). Only `q=2, L=16, layer=10` lies outside `t <= L/2`, and its shift from layer 8 (`-0.0062 ± 0.0128`) is within statistical error.

```bash
PYTHONDONTWRITEBYTECODE=1 bash verify.sh
```
- `check_output.txt` SHA-256: `8faf9ba96b5cb5aafbd1a053a65544d7d58e6ecf3d3987a9a11ff8daea7186a2` (byte-identical twice, `4/4` tamper tests rejected).
