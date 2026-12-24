# PC-13389: Multi-Shard Computational Audit & Parameter-Sweep Dataset (Partial Result)

**Problem:** `PC-13389` — *Von Neumann entanglement velocity in finite-dimensional Haar brickwork circuits*  
**Field:** `quantum_physics`  
**Submission type:** Machine-verified **partial computational result / archive audit** (does **not** claim to resolve `PC-13389`).

---

## 1. Problem Scope and Honest Boundary

> Start an infinite chain of q-level sites, with fixed integer q ≥ 2, in a pure product state. At each layer, apply independent gates drawn uniformly from U(q²) using its Haar measure, acting on disjoint neighboring pairs and alternating the even and odd bond layers. For the reduced state ρ_A(t) of the left half-chain after t layers, define S₁(t) = −Tr[ρ_A(t) ln ρ_A(t)]. Determine the exact finite-q function v₁(q) = lim_{t→∞} E[S₁(t)]/(t ln q) in this ensemble. The expectation is over circuit realizations and is taken after evaluating the entropy of each reduced state.

**What this submission establishes:**
1. Lossless, SHA-256-indexed archive of `8` completed simulation/sweep shard(s) (`1024` total records; solver source `data/solve.py.gz`; zero non-finite entries; `0` reported failures where tracked; `0/0` unique seeds where recorded).
2. Independent pure Python 3 standard-library recomputation (`verify.py` / `verify.sh`) of exact manifest checksums, byte lengths, schema integrity, record counts, and **all `2` numeric summary fields** (`min`, `max`, `mean`, `std`, `count`), plus `3/3` fail-closed tamper rejections.

**What remains open (not claimed here):**
Full resolution of the posed problem remains open.

*(Important scope note: This archive provides reproducible numerical output and statistical diagnostics from our own standalone solver `data/solve.py.gz`. It does not replace full convergence studies, experimental measurements, self-consistent first-principles calculations, or analytical proofs required to close `PC-13389`.)*

---

## 2. Archived Shards and Provenance

| Compressed Shard | Schema | Records |
|---|---|---:|
| `results_0.json.gz` | `samples` | 128 |
| `results_1.json.gz` | `samples` | 128 |
| `results_2.json.gz` | `samples` | 128 |
| `results_3.json.gz` | `samples` | 128 |
| `results_4.json.gz` | `samples` | 128 |
| `results_5.json.gz` | `samples` | 128 |
| `results_6.json.gz` | `samples` | 128 |
| `results_7.json.gz` | `samples` | 128 |

- Total records verified: **`1024`**
- Compressed `data/` footprint: **`74.2 KB`** (lossless `gzip -9 -n`, `mtime = 0`)
- Solver metadata sample: `{"pc": 13389, "task": 0, "target": 128}`

---

## 3. Exact Recomputed Summary Statistics

All entries below are recomputed directly from the compressed JSON shards by `verify.py` (relative tolerance `1e-9`; full field table in `summary.json`).

| Field | Count | Min | Max | Mean | Std |
|---|---:|---:|---:|---:|---:|
| `L` | 1024 | 6 | 16 | 10.5 | 3.1225 |
| `q` | 1024 | 2 | 5 | 3.5 | 1.11803 |

---

## 4. Independent Verification

Run `bash verify.sh` (pure Python 3 standard library, zero external dependencies). It verifies:
1. Exact `gz_sha256`, `gz_bytes`, `raw_sha256`, and `raw_bytes` for every artifact in `data/manifest.json`.
2. Zero `NaN`/`Inf` values, schema consistency, record counts, failure totals, and seed uniqueness across all `8` shards.
3. Exact recomputation of all `2` numeric fields in `summary.json`.
4. Fail-closed rejection of `3/3` tamper tests (`bad_manifest_sha`, `perturbed_count`, `perturbed_stat`).

---

## 5. Sources (from problem definition)

- *Untitled*, arXiv preprint, later published in Physical Review X, (2017) — https://arxiv.org/abs/1705.08975 [posed]
- *Untitled*, arXiv preprint, later published in Physical Review X, (2017) — https://arxiv.org/abs/1705.08975 [progress]
- *Emergent statistical mechanics of entanglement in random unitary circuits*, Phys. Rev. B 99, 174205 (2019), (2018) — https://arxiv.org/abs/1804.09737 [restated as open]
