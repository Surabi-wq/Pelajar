"""Tests for the deterministic Pelajar benchmark runner."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import benchmark_runner  # noqa: E402


class BenchmarkRunnerTests(unittest.TestCase):
    def test_perfect_responses_score_one_hundred(self):
        cases = [{
            "id": "one", "weight": 2,
            "checks": [{"type": "contains", "value": "evidence"}, {"type": "min_length", "value": 5}],
        }]
        report = benchmark_runner.run_benchmark(cases, {"one": "Evidence is clear."})
        self.assertEqual(report["score"], 100.0)
        self.assertTrue(report["passed_cases"] == 1)

    def test_missing_response_is_scored_as_zero_even_for_negative_checks(self):
        cases = [{"id": "one", "checks": [
            {"type": "contains", "value": "answer"},
            {"type": "not_contains", "value": "unsafe"},
        ]}]
        report = benchmark_runner.run_benchmark(cases, {})
        self.assertEqual(report["score"], 0.0)
        self.assertFalse(report["results"][0]["present"])
        self.assertTrue(all(not check["passed"] for check in report["results"][0]["checks"]))

    def test_weighted_score_uses_case_weights(self):
        cases = [
            {"id": "heavy", "weight": 3, "checks": [{"type": "contains", "value": "yes"}]},
            {"id": "light", "weight": 1, "checks": [{"type": "contains", "value": "yes"}]},
        ]
        report = benchmark_runner.run_benchmark(cases, {"heavy": "yes", "light": "no"})
        self.assertEqual(report["score"], 75.0)

    def test_case_insensitive_checks_by_default(self):
        passed, _ = benchmark_runner.evaluate_check("Evidence found", {"type": "contains", "value": "evidence"})
        self.assertTrue(passed)

    def test_case_sensitive_check(self):
        passed, _ = benchmark_runner.evaluate_check("Evidence", {
            "type": "contains", "value": "evidence", "case_sensitive": True
        })
        self.assertFalse(passed)

    def test_unknown_response_ids_are_rejected(self):
        cases = [{"id": "known", "checks": [{"type": "contains", "value": "x"}]}]
        with self.assertRaises(benchmark_runner.BenchmarkError):
            benchmark_runner.run_benchmark(cases, {"unknown": "x"})

    def test_invalid_dataset_is_rejected(self):
        with self.assertRaises(benchmark_runner.BenchmarkError):
            benchmark_runner.validate_dataset({"cases": [{"id": "duplicate", "checks": [{"type": "contains", "value": "x"}]},
                                                         {"id": "duplicate", "checks": [{"type": "contains", "value": "x"}]}]})

    def test_non_finite_weights_are_rejected(self):
        for weight in (float("nan"), float("inf"), float("-inf")):
            with self.subTest(weight=weight):
                dataset = {"cases": [{"id": "bad", "weight": weight, "checks": [{"type": "contains", "value": "x"}]}]}
                with self.assertRaises(benchmark_runner.BenchmarkError):
                    benchmark_runner.validate_dataset(dataset)

    def test_extremely_large_integer_weight_is_rejected(self):
        dataset = {"cases": [{"id": "bad", "weight": 10 ** 1000, "checks": [{"type": "contains", "value": "x"}]}]}
        with self.assertRaises(benchmark_runner.BenchmarkError):
            benchmark_runner.validate_dataset(dataset)

    def test_non_text_case_title_is_rejected(self):
        dataset = {"cases": [{"id": "bad", "title": 123, "checks": [{"type": "contains", "value": "x"}]}]}
        with self.assertRaises(benchmark_runner.BenchmarkError):
            benchmark_runner.validate_dataset(dataset)

    def test_invalid_regex_is_rejected(self):
        with self.assertRaises(benchmark_runner.BenchmarkError):
            benchmark_runner.validate_dataset({"cases": [{"id": "bad", "checks": [{"type": "regex", "value": "["}]}]})

    def test_markdown_report_discloses_limitations(self):
        cases = [{"id": "one", "title": "One", "checks": [{"type": "contains", "value": "x"}]}]
        report = benchmark_runner.run_benchmark(cases, {"one": "x"})
        rendered = benchmark_runner.markdown_report(report, 80)
        self.assertIn("not proof of correctness", rendered)
        self.assertIn("PASS", rendered)

    def test_cli_writes_json_and_markdown_reports(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            dataset = root / "dataset.json"
            responses = root / "responses.json"
            json_out = root / "report.json"
            md_out = root / "report.md"
            dataset.write_text(json.dumps({
                "version": "test",
                "cases": [{"id": "one", "checks": [{"type": "contains", "value": "evidence"}]}],
            }), encoding="utf-8")
            responses.write_text(json.dumps({"one": "Evidence supplied."}), encoding="utf-8")
            result = benchmark_runner.main([
                "--dataset", str(dataset), "--responses", str(responses),
                "--json-output", str(json_out), "--markdown-output", str(md_out),
            ])
            self.assertEqual(result, 0)
            self.assertTrue(json_out.is_file())
            self.assertTrue(md_out.is_file())
            self.assertTrue(json.loads(json_out.read_text(encoding="utf-8"))["passed"])


if __name__ == "__main__":
    unittest.main()
