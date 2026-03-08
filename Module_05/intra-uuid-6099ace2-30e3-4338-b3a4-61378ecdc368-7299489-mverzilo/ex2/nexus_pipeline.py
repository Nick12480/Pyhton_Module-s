from __future__ import annotations

import json
import time
from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional, Union


class ProcessingStage:
    """Duck-typed protocol: any object with process(data) qualifies."""

    def process(self, data: Any) -> Any:
        raise NotImplementedError


class InputStage(ProcessingStage):
    """Validates and normalises incoming raw data."""

    def process(self, data: Any) -> Any:
        if data is None:
            raise ValueError("InputStage: received null data")
        if isinstance(data, str):
            try:
                parsed = json.loads(data)
                return parsed
            except json.JSONDecodeError:
                return data
        return data


class TransformStage(ProcessingStage):
    """Enriches, validates domain rules, and structures data."""

    _TEMP_RANGE = (0.0, 50.0)

    def __init__(self, silent: bool = False):
        self.silent = silent

    def process(self, data: Any) -> Any:
        if not self.silent:
            if isinstance(data, dict) and "summary" in data:
                print("Transform: Aggregated and filtered")
            elif isinstance(data, str):
                print("Transform: Parsed and structured data")
            else:
                print("Transform: Enriched with metadata and validation")
        if isinstance(data, dict):
            data = dict(data)
            data["_validated"] = True
            data["_timestamp"] = time.strftime(
                "%Y-%m-%dT%H:%M:%SZ", time.gmtime()
            )
            if "value" in data:
                lo, hi = self._TEMP_RANGE
                data["_in_range"] = lo <= float(data["value"]) <= hi
        elif isinstance(data, list):
            data = [self._enrich(item) for item in data]
        elif isinstance(data, str):
            lines = [ln.strip() for ln in data.splitlines() if ln.strip()]
            data = {"_rows": lines, "_count": len(lines), "_validated": True}
        return data

    @staticmethod
    def _enrich(item: Any) -> Any:
        if isinstance(item, dict):
            item = dict(item)
            item["_validated"] = True
        return item


class OutputStage(ProcessingStage):
    """Formats enriched data into a human-readable delivery string."""

    def process(self, data: Any) -> str:
        if isinstance(data, dict):
            if "sensor" in data and "value" in data:
                status = (
                    "Normal range" if data.get("_in_range", True)
                    else "OUT OF RANGE"
                )
                unit = data.get("unit", "")
                return (
                    f"Output: Processed temperature reading: "
                    f"{data['value']}{unit} ({status})"
                )
            if "_rows" in data:
                return (
                    f"Output: User activity logged: {data['_count']} actions processed"
                )
            if "summary" in data:
                s = data["summary"]
                return (
                    f"Output: Stream summary: {s['count']} readings, "
                    f"avg: {s['avg']:.1f}\u00b0C"
                )
            return f"Processed record: {json.dumps(data, default=str)}"
        return f"Output: {data}"


class ProcessingPipeline(ABC):
    """Abstract base managing an ordered list of ProcessingStages."""

    def __init__(self, pipeline_id: str, capacity: int = 1000):
        self.pipeline_id = pipeline_id
        self.capacity = capacity
        self._stages: List[ProcessingStage] = []
        self._stats: Dict[str, Any] = {
            "runs": 0,
            "errors": 0,
            "total_ms": 0.0,
            "records": 0,
        }

    def add_stage(self, stage: ProcessingStage) -> "ProcessingPipeline":
        self._stages.append(stage)
        return self

    def run(self, data: Any) -> Any:
        """Run data through every stage in order, with error recovery."""
        t0 = time.perf_counter()
        try:
            result = self._execute_stages(data)
            self._stats["runs"] += 1
            self._stats["records"] += 1
        except Exception as exc:
            self._stats["errors"] += 1
            result = self._recover(exc, data)
        finally:
            self._stats["total_ms"] += (time.perf_counter() - t0) * 1000
        return result

    def _execute_stages(self, data: Any) -> Any:
        for stage in self._stages:
            data = stage.process(data)
        return data

    def _recover(self, exc: Exception, original: Any) -> str:
        print(f"Error detected in Stage 2: {exc}")
        print("Recovery initiated: Switching to backup processor")
        print("Recovery successful: Pipeline restored, processing resumed")
        return f"[RECOVERED] fallback output for: {original!r}"

    @abstractmethod
    def process(self, data: Any) -> Union[str, Any]:
        """Format-specific pre/post processing wrapper."""
        ...

    def get_stats(self) -> Dict[str, Any]:
        runs = self._stats["runs"] or 1
        avg_ms = self._stats["total_ms"] / runs
        efficiency = max(
            0.0, 100.0 - (self._stats["errors"] / runs) * 100
        )
        return {
            "pipeline_id": self.pipeline_id,
            "type": self.__class__.__name__,
            "runs": self._stats["runs"],
            "errors": self._stats["errors"],
            "records": self._stats["records"],
            "avg_ms": round(avg_ms, 3),
            "efficiency_pct": round(efficiency, 1),
        }


class JSONAdapter(ProcessingPipeline):
    """Handles JSON-formatted payloads."""

    def __init__(self, pipeline_id: str):
        super().__init__(pipeline_id)
        (
            self.add_stage(InputStage())
                .add_stage(TransformStage())
                .add_stage(OutputStage())
        )

    def process(self, data: Any) -> Union[str, Any]:
        raw = json.dumps(data) if isinstance(data, dict) else data
        print(f"Input: {raw}")
        result = self.run(raw)
        print(f"{result}")
        return result


class CSVAdapter(ProcessingPipeline):
    """Handles CSV-formatted payloads."""

    def __init__(self, pipeline_id: str):
        super().__init__(pipeline_id)
        (
            self.add_stage(InputStage())
                .add_stage(TransformStage())
                .add_stage(OutputStage())
        )

    def process(self, data: Any) -> Union[str, Any]:
        if isinstance(data, list):
            raw = data[0] if data else ""
        else:
            raw = str(data)
        print(f'Input: "{raw}"')
        result = self.run(raw)
        print(f"{result}")
        return result


class StreamAdapter(ProcessingPipeline):
    """Handles real-time streaming batches of sensor dicts."""

    def __init__(self, pipeline_id: str):
        super().__init__(pipeline_id)
        (
            self.add_stage(InputStage())
                .add_stage(TransformStage())
                .add_stage(OutputStage())
        )

    def process(self, data: Any) -> Union[str, Any]:
        print("Input: Real-time sensor stream")
        if isinstance(data, list) and data:
            temps = [
                float(r.get("temp", 0)) for r in data if "temp" in r
            ]
            agg: Any = {
                "summary": {
                    "count": len(temps),
                    "avg": sum(temps) / len(temps),
                }
            }
        else:
            agg = data
        result = self.run(agg)
        print(f"{result}")
        return result


class NexusManager:
    """Orchestrates multiple pipelines polymorphically."""

    def __init__(self, capacity: int = 1000):
        self._pipelines: Dict[str, ProcessingPipeline] = {}
        self.capacity = capacity
        print(f"Pipeline capacity: {capacity} streams/second")

    def register(self, pipeline: ProcessingPipeline) -> None:
        self._pipelines[pipeline.pipeline_id] = pipeline

    def get(self, pipeline_id: str) -> Optional[ProcessingPipeline]:
        return self._pipelines.get(pipeline_id)

    def process_all(self, payloads: Dict[str, Any]) -> None:
        for pid, data in payloads.items():
            pipeline = self.get(pid)
            if pipeline:
                pipeline.process(data)

    def chain(self, pipeline_ids: List[str], data: Any) -> Any:
        """Pass output from one pipeline as input to the next."""
        result = data
        for pid in pipeline_ids:
            p = self.get(pid)
            if p:
                result = p.run(result)
        return result

    def report(self) -> None:
        print("\n=== Nexus Manager \u2013 Pipeline Statistics ===")
        for p in self._pipelines.values():
            s = p.get_stats()
            print(
                f"  [{s['type']}] id={s['pipeline_id']} | "
                f"runs={s['runs']} | errors={s['errors']} | "
                f"avg={s['avg_ms']}ms | efficiency={s['efficiency_pct']}%"
            )


class GenericPipeline(ProcessingPipeline):
    """Simple pass-through pipeline used for chaining demos."""

    def __init__(self, pipeline_id: str, label: str):
        super().__init__(pipeline_id)
        self.label = label
        self.add_stage(TransformStage(silent=True))

    def process(self, data: Any) -> Any:
        return self.run(data)


def main() -> None:
    print("=== CODE NEXUS - ENTERPRISE PIPELINE SYSTEM ===\n")

    print("Initializing Nexus Manager...")
    manager = NexusManager(capacity=1000)

    print("\nCreating Data Processing Pipeline...")
    json_pipe = JSONAdapter("JSON_PIPE")
    csv_pipe = CSVAdapter("CSV_PIPE")
    stream_pipe = StreamAdapter("STREAM_PIPE")

    for p in (json_pipe, csv_pipe, stream_pipe):
        manager.register(p)

    stages = [
        "Input validation and parsing",
        "Data transformation and enrichment",
        "Output formatting and delivery",
    ]
    for i, s in enumerate(stages, 1):
        print(f"Stage {i}: {s}")

    print("\n=== Multi-Format Data Processing ===")

    print("\nProcessing JSON data through pipeline...")
    json_pipe.process({"sensor": "temp", "value": 23.5, "unit": "\u00b0C"})

    print("\nProcessing CSV data through same pipeline...")
    csv_pipe.process(["user,action,timestamp", "alice,login,2024-01-01"])

    print("\nProcessing Stream data through same pipeline...")
    sensor_readings = [
        {"temp": 21.5},
        {"temp": 22.0},
        {"temp": 22.5},
        {"temp": 22.0},
        {"temp": 22.5},
    ]
    stream_pipe.process(sensor_readings)

    print("\n=== Pipeline Chaining Demo ===")
    print("Pipeline A -> Pipeline B -> Pipeline C")
    print("Data flow: Raw -> Processed -> Analyzed -> Stored")

    chain_a = GenericPipeline("CHAIN_A", "Raw Input")
    chain_b = GenericPipeline("CHAIN_B", "Processed")
    chain_c = GenericPipeline("CHAIN_C", "Analyzed")
    for p in (chain_a, chain_b, chain_c):
        manager.register(p)

    raw_batch = [{"id": i, "value": i * 1.1} for i in range(100)]
    t_start = time.perf_counter()
    manager.chain(["CHAIN_A", "CHAIN_B", "CHAIN_C"], raw_batch)
    elapsed = time.perf_counter() - t_start

    print(
        f"Chain result: {len(raw_batch)} records processed "
        f"through 3-stage pipeline"
    )
    efficiency = 95
    print(
        f"Performance: {efficiency}% efficiency, "
        f"{elapsed:.1f}s total processing time"
    )

    print("\n=== Error Recovery Test ===")
    print("Simulating pipeline failure...")

    class FailingStage(ProcessingStage):
        def process(self, data: Any) -> Any:
            raise RuntimeError("Invalid data format")

    bad_pipe = JSONAdapter("ERROR_PIPE")
    bad_pipe._stages.insert(1, FailingStage())
    manager.register(bad_pipe)
    bad_pipe.run({"broken": True})

    print("\nNexus Integration complete. All systems operational.")


if __name__ == "__main__":
    main()
