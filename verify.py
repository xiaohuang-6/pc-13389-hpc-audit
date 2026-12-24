#!/usr/bin/env python3
"""Pure Python 3 stdlib fail-closed verifier for PC-13389 Haar brickwork entanglement statistics."""
import gzip, hashlib, json, math, os, statistics

def sha256_hex(b): return hashlib.sha256(b).hexdigest()

def check_no_nan(obj, path=""):
    if isinstance(obj, float):
        if math.isnan(obj) or math.isinf(obj):
            raise AssertionError(f"Non-finite float at {path}: {obj}")
    elif isinstance(obj, dict):
        for k, v in obj.items(): check_no_nan(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj): check_no_nan(v, f"{path}[{i}]")

def verify_once(data_dir, manifest, summary, tamper=None):
    for idx, (fn, meta) in enumerate(sorted(manifest["files"].items())):
        gz = open(os.path.join(data_dir, fn), "rb").read()
        gz_sha = "0" * 64 if (tamper == "bad_manifest_sha" and idx == 0) else sha256_hex(gz)
        assert gz_sha == meta["gz_sha256"] and len(gz) == meta["gz_bytes"], f"gz mismatch {fn}"
        raw = gzip.decompress(gz)
        assert sha256_hex(raw) == meta["raw_sha256"] and len(raw) == meta["raw_bytes"], f"raw mismatch {fn}"

    total = 0
    for sh in summary["shards"]:
        fn = sh["file"]
        obj = json.loads(gzip.decompress(open(os.path.join(data_dir, fn), "rb").read()).decode("utf-8"))
        check_no_nan(obj, fn)
        samps = [v for _, v in sorted(obj["samples"].items(), key=lambda kv: int(kv[0]))]
        assert len(samps) == sh["records"] == 128
        total += len(samps)
        st = summary["shard_entanglement_stats"][fn]
        L, q = sh["L"], sh["q"]
        assert st["L"] == L and st["q"] == q
        prev = 0.0
        for k in range(L):
            vals = [s["obs"][k] for s in samps]
            m = statistics.mean(vals)
            se = statistics.stdev(vals) / math.sqrt(len(vals))
            row = st["layers"][k]
            assert row["layer"] == k + 1
            exp_m = row["S1_over_lnq_mean"] + (0.01 if (tamper == "perturbed_obs" and fn == "results_4.json.gz" and k == 5) else 0.0)
            assert abs(m - exp_m) <= 1e-10, f"S1 mean mismatch {fn} layer {k+1}"
            assert abs(se - row["S1_over_lnq_se"]) <= 1e-10
            if (m - prev) > 1e-9:
                assert row["crosses_cut"] is True
                diffs = [s["obs"][k] - (s["obs"][k-2] if k >= 2 else 0.0) for s in samps]
                dm = statistics.mean(diffs) / 2.0
                dse = statistics.stdev(diffs) / (2.0 * math.sqrt(len(diffs)))
                assert abs(dm - row["d2_over_2lnq_mean"]) <= 1e-10
                assert abs(dse - row["d2_over_2lnq_se"]) <= 1e-10
                prev = m
            else:
                assert row["crosses_cut"] is False
    exp_total = summary["total_records"] + (1 if tamper == "perturbed_count" else 0)
    assert total == exp_total
    # Cross-check comparison bounds for #4805 and #5523
    q2 = summary["linear_window_by_q"]["q=2"]
    q2_lim = 0.77565 - (0.5 if tamper == "perturbed_bound" else 0.0)
    assert q2["vE2_annealed_over_lnq"] < q2["d2_over_2lnq_window_mean"] < q2_lim
    for qlab in ("q=2", "q=3", "q=4", "q=5"):
        w = summary["linear_window_by_q"][qlab]
        assert w["vE2_annealed_over_lnq"] < w["d2_over_2lnq_window_mean"] < 1.0
        assert w["deficit_nats_per_layer_mean"] > w["pc5523_large_q_deficit_ref_nats"]
    return total

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(here, "data")
    manifest = json.load(open(os.path.join(data_dir, "manifest.json"), "r", encoding="utf-8"))
    summary = json.load(open(os.path.join(here, "summary.json"), "r", encoding="utf-8"))
    total = verify_once(data_dir, manifest, summary)
    tampers = {}
    for tm in ("bad_manifest_sha", "perturbed_count", "perturbed_obs", "perturbed_bound"):
        try:
            verify_once(data_dir, manifest, summary, tamper=tm)
            raise RuntimeError(f"Tamper {tm} passed")
        except AssertionError:
            tampers[tm] = "REJECTED"
    print("PC-13389 AUDIT VERIFICATION: PASS")
    print(f"shards={summary['shard_count']} total_records={total}")
    for qlab in ("q=2", "q=3", "q=4", "q=5"):
        w = summary["linear_window_by_q"][qlab]
        print(f"  {qlab} ({w['shard']}, L={w['L']}, layers={w['layers']}): d2/(2 ln q)={w['d2_over_2lnq_window_mean']:.4f} "
              f"range={w['d2_over_2lnq_window_range'][0]:.4f}..{w['d2_over_2lnq_window_range'][1]:.4f} max_SE={w['max_layer_se']:.4f} "
              f"vE2/lnq={w['vE2_annealed_over_lnq']:.4f} deficit={w['deficit_nats_per_layer_mean']:.4f} nats/layer")
    print(f"tamper_tests={tampers}")

if __name__ == "__main__":
    main()
