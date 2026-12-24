# PC-13389: Finite-Size Haar Brickwork Entanglement Velocity Estimates and Comparison with #4805 / #5523

Machine-verified **partial computational result** for Physics Commons problem **`PC-13389`** (*Von Neumann entanglement velocity in finite-dimensional Haar brickwork circuits*), computed directly from the `obs` field (`S_1(t)/ln q`) across all **8 shards** (`1,024` trajectories, `n = 128` per `(L, q)`).

> **Honest scope boundary:** These are **finite-size, finite-time open-chain** simulations (`L <= 16`, `t <= L`). They do **not** prove the asymptotic `L -> infty, t -> infty` value of `v_1(q)`.

## 1. Layer Parity & Finite-Size / Saturation Separation

In `data/solve.py.gz`, each `t`-step (`layer = 1..L`) applies one brickwork layer with open boundary conditions. Because the half-chain cut lies between sites `L/2 - 1` and `L/2`, a gate crosses the cut **only on alternating layers**:
- odd layers (`1, 3, 5, ...`) when `L/2` is odd (`L = 14, 10, 6`);
- even layers (`2, 4, 6, ...`) when `L/2` is even (`L = 16, 12, 8`).

Consequently, the unbiased per-layer increment estimator across one full brickwork period (2 layers) is
$$\hat{v}_1^{(2)}(t) = \frac{E[S_1(t) - S_1(t-2)]}{2\ln q},$$
which separates three regimes cleanly:
1. **Early product-state transient** (first crossing, where `E[S_1]` equals the single-gate Haar average `S_1gate/ln q`: e.g. `q=2, L=14` layer 1 gives `0.4872 ± 0.0245` vs exact `0.4809`).
2. **Intermediate pre-saturation window** (`S_1 << S_Page`, away from the initial transient and before light-cone boundary reflection reaches the half-chain cut).
3. **Late open-chain Page saturation** (`E[S_1] -> S_Page`, driving `\Delta_2 S_1/(2\ln q)` sharply down — e.g. `q=5, L=8` falls from `0.6393` at layer 4 to `0.1046` at layer 8; `q=4, L=8` falls from `0.5935` to `0.1415`).

## 2. Concrete Pre-Saturation Estimates vs. `#4805` and `#5523`

| $q$ | Shard (`L`) | Linear layers | $\Delta_2 S_1/(2\ln q)$ mean (range) | Max SE | Annealed $v_E^{(2)}/\ln q$ | $S_{\mathrm{Page}}/\ln q$ | Comparison with accepted bounds |
|---:|:---|:---:|---:|---:|---:|---:|:---|
| 2 | `results_4.json.gz` (`L=16`) | [6, 8, 10] | `0.3752` (`0.3702–0.3792`) | `±0.0088` | `0.3219` | `7.28` | < `0.77565` (#5523) |
| 3 | `results_5.json.gz` (`L=12`) | [4, 6] | `0.5169` (`0.5111–0.5228`) | `±0.0034` | `0.4650` | `5.54` | deficit `0.5307` nats/layer > `119/384 = 0.3099` (#5523) & `0.25` (#4805) |
| 4 | `results_6.json.gz` (`L=10`) | [5] | `0.5901` (`0.5901–0.5901`) | `±0.0011` | `0.5437` | `4.64` | deficit `0.5682` nats/layer > `119/384 = 0.3099` (#5523) & `0.25` (#4805) |
| 5 | `results_7.json.gz` (`L=8`) | [4] | `0.6393` (`0.6393–0.6393`) | `±0.0011` | `0.5937` | `3.69` | deficit `0.5806` nats/layer > `119/384 = 0.3099` (#5523) & `0.25` (#4805) |

**Comparison notes:**
- Accepted issue **`#4805`** proves `limsup s_t/t <= inf_m b_m/(2m)` and `limsup s_t/t <= ln q - 1/4 + o(1)` as `q -> infty` (deficit order `1/ln q`).
- Accepted issue **`#5523`** sharpens this with a four-layer Choi bound: for qubits (`q=2`), **`s_t/(t ln 2) < 0.77565`**, and at large `q`, the deficit exceeds **`119/384 = 0.3099` nats/layer**.
- Across all four simulated local dimensions (`q = 2, 3, 4, 5`), our finite-`L` pre-saturation slopes lie strictly **above** the annealed purity lower bound `v_E^(2)/ln q = log_q((q^2+1)/(2q))` (by `+0.046` to `+0.053` in units of `ln q`, matching `S_1 >= S_2`) and strictly **below** the `#5523` qubit upper bound (`0.3752 < 0.77565` for `q=2`, with finite-`L` deficits `0.4331, 0.5307, 0.5682, 0.5806` nats/layer). Because finite-`L` open chains slightly underestimate the thermodynamic slope once boundary effects begin (e.g. `q=2, L=16` drifts from `0.3792` at layer 6 to `0.3702` at layer 10), these numbers are reported strictly as **finite-size empirical estimates with SEs**, not rigorous lower bounds on `v_1(q)`.

## 3. Full Crossing-Layer Tables (All 8 Shards)

### `results_0.json.gz` (`L=14`, `q=2`, `n=128`, `S_Page/ln q = 6.2787`, `v_E^(2)/ln q = 0.3219`)
| Layer $t$ | $E[S_1(t)/\ln q] \pm \mathrm{SE}$ | $E[S_1(t)/(t\ln q)] \pm \mathrm{SE}$ | $\Delta_2 S_1/(2\ln q) \pm \mathrm{SE}$ | Deficit (nats/layer) ||---:|---:|---:|---:|---:|| 1 | `0.4872 ± 0.0245` | `0.4872 ± 0.0245` | `0.2436 ± 0.0122` | `0.5243` || 3 | `1.3018 ± 0.0250` | `0.4339 ± 0.0083` | `0.4073 ± 0.0125` | `0.4108` || 5 | `2.0568 ± 0.0239` | `0.4114 ± 0.0048` | `0.3775 ± 0.0079` | `0.4315` || 7 | `2.7639 ± 0.0238` | `0.3948 ± 0.0034` | `0.3535 ± 0.0085` | `0.4481` || 9 | `3.4695 ± 0.0253` | `0.3855 ± 0.0028` | `0.3528 ± 0.0081` | `0.4486` || 11 | `4.1495 ± 0.0240` | `0.3772 ± 0.0022` | `0.3400 ± 0.0074` | `0.4575` || 13 | `4.7211 ± 0.0204` | `0.3632 ± 0.0016` | `0.2858 ± 0.0059` | `0.4950` |
### `results_1.json.gz` (`L=10`, `q=3`, `n=128`, `S_Page/ln q = 4.5449`, `v_E^(2)/ln q = 0.4650`)
| Layer $t$ | $E[S_1(t)/\ln q] \pm \mathrm{SE}$ | $E[S_1(t)/(t\ln q)] \pm \mathrm{SE}$ | $\Delta_2 S_1/(2\ln q) \pm \mathrm{SE}$ | Deficit (nats/layer) ||---:|---:|---:|---:|---:|| 1 | `0.6130 ± 0.0112` | `0.6130 ± 0.0112` | `0.3065 ± 0.0056` | `0.7619` || 3 | `1.6912 ± 0.0089` | `0.5637 ± 0.0030` | `0.5391 ± 0.0043` | `0.5063` || 5 | `2.7190 ± 0.0086` | `0.5438 ± 0.0017` | `0.5139 ± 0.0025` | `0.5341` || 7 | `3.5859 ± 0.0069` | `0.5123 ± 0.0010` | `0.4335 ± 0.0020` | `0.6224` || 9 | `4.1316 ± 0.0040` | `0.4591 ± 0.0004` | `0.2728 ± 0.0020` | `0.7989` |
### `results_2.json.gz` (`L=8`, `q=4`, `n=128`, `S_Page/ln q = 3.6393`, `v_E^(2)/ln q = 0.5437`)
| Layer $t$ | $E[S_1(t)/\ln q] \pm \mathrm{SE}$ | $E[S_1(t)/(t\ln q)] \pm \mathrm{SE}$ | $\Delta_2 S_1/(2\ln q) \pm \mathrm{SE}$ | Deficit (nats/layer) ||---:|---:|---:|---:|---:|| 2 | `1.2830 ± 0.0066` | `0.6415 ± 0.0033` | `0.6415 ± 0.0033` | `0.4970` || 4 | `2.4701 ± 0.0055` | `0.6175 ± 0.0014` | `0.5935 ± 0.0017` | `0.5635` || 6 | `3.2728 ± 0.0029` | `0.5455 ± 0.0005` | `0.4014 ± 0.0016` | `0.8299` || 8 | `3.5558 ± 0.0009` | `0.4445 ± 0.0001` | `0.1415 ± 0.0011` | `1.1901` |
### `results_3.json.gz` (`L=6`, `q=5`, `n=128`, `S_Page/ln q = 2.6894`, `v_E^(2)/ln q = 0.5937`)
| Layer $t$ | $E[S_1(t)/\ln q] \pm \mathrm{SE}$ | $E[S_1(t)/(t\ln q)] \pm \mathrm{SE}$ | $\Delta_2 S_1/(2\ln q) \pm \mathrm{SE}$ | Deficit (nats/layer) ||---:|---:|---:|---:|---:|| 1 | `0.7096 ± 0.0053` | `0.7096 ± 0.0053` | `0.3548 ± 0.0027` | `1.0384` || 3 | `2.0107 ± 0.0039` | `0.6702 ± 0.0013` | `0.6506 ± 0.0019` | `0.5624` || 5 | `2.5828 ± 0.0013` | `0.5166 ± 0.0003` | `0.2861 ± 0.0015` | `1.1490` |
### `results_4.json.gz` (`L=16`, `q=2`, `n=128`, `S_Page/ln q = 7.2787`, `v_E^(2)/ln q = 0.3219`)
| Layer $t$ | $E[S_1(t)/\ln q] \pm \mathrm{SE}$ | $E[S_1(t)/(t\ln q)] \pm \mathrm{SE}$ | $\Delta_2 S_1/(2\ln q) \pm \mathrm{SE}$ | Deficit (nats/layer) ||---:|---:|---:|---:|---:|| 2 | `0.8955 ± 0.0208` | `0.4478 ± 0.0104` | `0.4478 ± 0.0104` | `0.3828` || 4 | `1.6775 ± 0.0218` | `0.4194 ± 0.0054` | `0.3910 ± 0.0099` | `0.4222` || 6 | `2.4358 ± 0.0226` | `0.4060 ± 0.0038` | `0.3792 ± 0.0085` | `0.4303` || 8 | `3.1886 ± 0.0224` | `0.3986 ± 0.0028` | `0.3764 ± 0.0088` | `0.4323` || 10 | `3.9289 ± 0.0225` | `0.3929 ± 0.0022` | `0.3702 ± 0.0072` | `0.4366` || 12 | `4.5802 ± 0.0216` | `0.3817 ± 0.0018` | `0.3257 ± 0.0073` | `0.4674` || 14 | `5.1718 ± 0.0199` | `0.3694 ± 0.0014` | `0.2958 ± 0.0062` | `0.4881` || 16 | `5.7208 ± 0.0193` | `0.3575 ± 0.0012` | `0.2745 ± 0.0056` | `0.5029` |
### `results_5.json.gz` (`L=12`, `q=3`, `n=128`, `S_Page/ln q = 5.5449`, `v_E^(2)/ln q = 0.4650`)
| Layer $t$ | $E[S_1(t)/\ln q] \pm \mathrm{SE}$ | $E[S_1(t)/(t\ln q)] \pm \mathrm{SE}$ | $\Delta_2 S_1/(2\ln q) \pm \mathrm{SE}$ | Deficit (nats/layer) ||---:|---:|---:|---:|---:|| 2 | `1.1464 ± 0.0100` | `0.5732 ± 0.0050` | `0.5732 ± 0.0050` | `0.4689` || 4 | `2.1921 ± 0.0088` | `0.5480 ± 0.0022` | `0.5228 ± 0.0034` | `0.5242` || 6 | `3.2142 ± 0.0082` | `0.5357 ± 0.0014` | `0.5111 ± 0.0021` | `0.5372` || 8 | `4.1455 ± 0.0068` | `0.5182 ± 0.0009` | `0.4657 ± 0.0019` | `0.5870` || 10 | `4.8457 ± 0.0053` | `0.4846 ± 0.0005` | `0.3501 ± 0.0015` | `0.7140` || 12 | `5.2479 ± 0.0027` | `0.4373 ± 0.0002` | `0.2011 ± 0.0015` | `0.8777` |
### `results_6.json.gz` (`L=10`, `q=4`, `n=128`, `S_Page/ln q = 4.6393`, `v_E^(2)/ln q = 0.5437`)
| Layer $t$ | $E[S_1(t)/\ln q] \pm \mathrm{SE}$ | $E[S_1(t)/(t\ln q)] \pm \mathrm{SE}$ | $\Delta_2 S_1/(2\ln q) \pm \mathrm{SE}$ | Deficit (nats/layer) ||---:|---:|---:|---:|---:|| 1 | `0.6517 ± 0.0081` | `0.6517 ± 0.0081` | `0.3259 ± 0.0040` | `0.9346` || 3 | `1.8700 ± 0.0060` | `0.6233 ± 0.0020` | `0.6092 ± 0.0029` | `0.5418` || 5 | `3.0502 ± 0.0052` | `0.6100 ± 0.0010` | `0.5901 ± 0.0011` | `0.5682` || 7 | `3.9976 ± 0.0038` | `0.5711 ± 0.0005` | `0.4737 ± 0.0010` | `0.7296` || 9 | `4.4594 ± 0.0015` | `0.4955 ± 0.0002` | `0.2309 ± 0.0012` | `1.0662` |
### `results_7.json.gz` (`L=8`, `q=5`, `n=128`, `S_Page/ln q = 3.6893`, `v_E^(2)/ln q = 0.5937`)
| Layer $t$ | $E[S_1(t)/\ln q] \pm \mathrm{SE}$ | $E[S_1(t)/(t\ln q)] \pm \mathrm{SE}$ | $\Delta_2 S_1/(2\ln q) \pm \mathrm{SE}$ | Deficit (nats/layer) ||---:|---:|---:|---:|---:|| 2 | `1.3593 ± 0.0043` | `0.6796 ± 0.0022` | `0.6796 ± 0.0022` | `0.5156` || 4 | `2.6378 ± 0.0038` | `0.6595 ± 0.0009` | `0.6393 ± 0.0011` | `0.5806` || 6 | `3.4432 ± 0.0017` | `0.5739 ± 0.0003` | `0.4027 ± 0.0012` | `0.9614` || 8 | `3.6523 ± 0.0003` | `0.4565 ± 0.0000` | `0.1046 ± 0.0007` | `1.4411` |

## 4. Verification

`PYTHONDONTWRITEBYTECODE=1 bash verify.sh` (pure Python 3 stdlib, byte-identical across 2 runs, `4/4` fail-closed tamper tests rejected):
- `check_output.txt` SHA-256: `8faf9ba96b5cb5aafbd1a053a65544d7d58e6ecf3d3987a9a11ff8daea7186a2`.
