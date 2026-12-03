"""Package the numerical Spark run and derive the dashboard's weather-only snapshot."""
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
import sys

import pyarrow as pa
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from multi_hazard_weather_monitoring.dashboard_gold import digest, load_manifest, signature

W4_SOURCE = "workshop_4/evidence/integration_20261128/integration_20261128T152829.json"
RELEASE = "weather_20261202"


def write_json(path, data):
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")


def publish(snapshot, source, target, recorded):
    target.mkdir(parents=True, exist_ok=True)
    old_identity = recorded["identity"]
    identity = {
        "batch_id": snapshot.batch_id,
        "config": {"schema_version": snapshot.schema_version},
        "parent_manifest_sha256": snapshot.manifest_sha256,
        "method": "Weather-only selection of existing columns and metrics",
    }
    if "inputs" in old_identity:
        identity["inputs"] = old_identity["inputs"]
        identity["config"].update({key: old_identity["config"][key] for key in
                                   ("start", "end", "iqr_multiplier", "zscore_threshold")})
    outputs = {}
    for name in snapshot.datasets:
        frame = snapshot.frame(name)
        table = pa.Table.from_pandas(frame, preserve_index=False)
        path = target / (name + ".parquet")
        pq.write_table(table, path)
        outputs[name] = {
            "path": path.relative_to(ROOT).as_posix(),
            "sha256": digest(path.read_bytes()),
            "bytes": path.stat().st_size,
            "rows": len(frame),
            "schema": {"type": "arrow", "fields": [
                {"name": field.name, "type": str(field.type), "nullable": field.nullable}
                for field in table.schema
            ]},
        }
    result = {
        "identity": identity,
        "signature": signature(identity),
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "parent_gold_generated_at_utc": snapshot.data_generated_at_utc,
        "source_receipt": source,
        "outputs": outputs,
    }
    if "counts" in recorded:
        result["counts"] = recorded["counts"]
    manifest = target / "manifest.json"
    write_json(manifest, result)
    verified = load_manifest(ROOT, manifest.relative_to(ROOT).as_posix())
    for name in snapshot.datasets:
        assert verified.frame(name).equals(snapshot.frame(name)), name
    return manifest, result


def main():
    from multi_hazard_weather_monitoring.dashboard_gold import load_portable

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spark-manifest", required=True, help="Relative Gold manifest produced by Spark")
    parser.add_argument("--w3-only", action="store_true")
    args = parser.parse_args()
    w3 = load_manifest(ROOT, args.spark_manifest)
    w3_source = json.loads((ROOT / args.spark_manifest).read_text())
    target = ROOT / "workshop_3/samples" / RELEASE
    target.mkdir(parents=True, exist_ok=True)
    w3_result = dict(w3_source, outputs={})
    for name, spec in w3_source["outputs"].items():
        path = target / (name + ".parquet")
        body = (ROOT / spec["path"]).read_bytes()
        assert digest(body) == spec["sha256"]
        path.write_bytes(body)
        w3_result["outputs"][name] = dict(spec, path=path.relative_to(ROOT).as_posix())
    manifest = target / "manifest.json"
    write_json(manifest, w3_result)
    index_path = manifest.with_name("index.json")
    write_json(index_path, {
        "dag_run_id": w3.batch_id,
        "sample_manifest_path": manifest.relative_to(ROOT).as_posix(),
        "manifest_sha256": digest(manifest.read_bytes()),
        "outputs": {name: dict(item, sample_path=item["path"])
                    for name, item in w3_result["outputs"].items()},
    })
    index_relative = index_path.relative_to(ROOT).as_posix()
    load_portable(ROOT, index_relative, digest(index_path.read_bytes()))
    for config in ("config/workshop4_gold.json", "config/workshop4_pipeline_gold.json"):
        config_path = ROOT / config
        body = json.loads(config_path.read_text())
        body.update(base_index=index_relative, base_index_sha256=digest(index_path.read_bytes()),
                    base_manifest=manifest.relative_to(ROOT).as_posix())
        write_json(config_path, body)
    print("W3", {role: value["rows"] for role, value in w3_result["outputs"].items()})
    if args.w3_only:
        return
    w4_manifest = json.loads((ROOT / W4_SOURCE).read_text())["dashboard_manifest"]
    w4_original = json.loads((ROOT / w4_manifest).read_text())
    w4 = load_manifest(ROOT, w4_manifest)
    _, w4_result = publish(w4, W4_SOURCE, ROOT / "workshop_4/samples" / RELEASE, w4_original)
    print("W4", {role: value["rows"] for role, value in w4_result["outputs"].items()})


if __name__ == "__main__":
    main()
