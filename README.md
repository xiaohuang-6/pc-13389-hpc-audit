# PC-13389 Haar Brickwork Entanglement Velocity Audit (Partial Result)

Machine-verified **partial computational result** for Physics Commons problem **`PC-13389`** (*Von Neumann entanglement velocity in finite-dimensional Haar brickwork circuits*), analyzing the `obs` field (`S_1(t)/ln q`) across all **8 shards (`1,024` trajectories, `n = 128` each, `q in {2,3,4,5}`, `L <= 16`)**:
- Separates early product-state transient, intermediate pre-saturation linear window, and late open-chain Page saturation via the 2-layer crossing increment `d2/(2 ln q)`.
- Pre-saturation estimates (with SEs): `q=2` (`L=16`, layers `6,8,10`) `0.3752` (`±0.0088`), `q=3` (`L=12`, `4,6`) `0.5169` (`±0.0034`), `q=4` (`L=10`, `5`) `0.5901` (`±0.0011`), `q=5` (`L=8`, `4`) `0.6393` (`±0.0011`) — all strictly above `v_E^(2)/ln q = log_q((q^2+1)/(2q))` (`0.3219, 0.4650, 0.5437, 0.5937`) and consistent with accepted upper bounds **`#4805`** and **`#5523`** (`q=2: 0.3752 < 0.77565`; deficits `0.4331–0.5806` nats/layer).
- Explicit scope boundary: finite-size open chains (`L <= 16`), not an asymptotic proof of `v_1(q)`.

```bash
PYTHONDONTWRITEBYTECODE=1 bash verify.sh
```
- `check_output.txt` SHA-256: `8faf9ba96b5cb5aafbd1a053a65544d7d58e6ecf3d3987a9a11ff8daea7186a2` (byte-identical twice, `4/4` tamper tests rejected).
