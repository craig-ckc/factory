import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "plugins/factory/scripts/design_catalog.py"
spec = importlib.util.spec_from_file_location("design_catalog", SCRIPT)
catalog = importlib.util.module_from_spec(spec)
spec.loader.exec_module(catalog)


class DesignCatalogTests(unittest.TestCase):
    def cli(self, *arguments, cwd=None):
        return subprocess.run([sys.executable, str(SCRIPT), *arguments], cwd=cwd,
                              capture_output=True, text=True)

    def copied_catalog(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        dest = Path(folder.name) / "catalog"
        shutil.copytree(catalog.CATALOG_DIR, dest)
        return dest

    @staticmethod
    def canonical(value):
        return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"),
                                        ensure_ascii=False).encode("utf-8")).hexdigest()

    def update_canonical_receipt(self, folder, kind, value):
        (folder / f"{kind}.json").write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")
        path = folder / "manifest.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["datasets"][kind]["canonical_sha256"] = self.canonical(value)
        path.write_text(json.dumps(data), encoding="utf-8")

    def test_pinned_data_and_declared_graph_validate(self):
        result = catalog.validate_all()
        self.assertEqual(result["counts"], {
            "directions": 20, "types": 44, "palettes": 56, "heroes": 58,
            "sections": 185, "sites": 202, "app-styles": 7, "app-shells": 5,
            "app-patterns": 25, "app-kinds": 13,
        })
        self.assertEqual(result["source_commit"], catalog.COMMIT)
        missing = result["declared_unresolved_references"]
        self.assertEqual(len(missing), 6)
        self.assertTrue(all(r["kind"] == "directions" and r["target_kind"] == "sites" for r in missing))

    def test_default_is_bounded_summaries_in_stable_id_order(self):
        left = catalog.retrieve("directions")
        right = catalog.retrieve("directions")
        self.assertEqual(left, right)
        self.assertEqual(left["returned"], 8)
        self.assertEqual(left["next_offset"], 8)
        ids = [row["id"] for row in left["records"]]
        self.assertEqual(ids, sorted(ids))
        self.assertTrue(all("summary" in r and "grammar" not in r for r in left["records"]))
        self.assertIn("authority", left["usage"])
        self.assertIn("pointers", left["usage"])

    def test_pagination_has_no_duplicate_or_missing_records(self):
        first = catalog.retrieve("directions", limit=13)
        second = catalog.retrieve("directions", limit=13, offset=first["next_offset"])
        ids = [r["id"] for r in first["records"] + second["records"]]
        self.assertEqual(len(ids), 20)
        self.assertEqual(len(set(ids)), 20)
        self.assertIsNone(second["next_offset"])
        self.assertEqual(catalog.retrieve("directions", offset=999)["returned"], 0)

    def test_find_requires_all_terms_and_handles_unicode(self):
        result = catalog.retrieve("app-patterns", query="SOLAR battery")
        self.assertEqual([r["id"] for r in result["records"]], ["power-flow"])
        self.assertEqual(catalog.retrieve("app-patterns", query="solar nonexistentterm")["total"], 0)
        self.assertEqual([r["id"] for r in catalog.retrieve("app-patterns", query="café")["records"]], ["sell-out-strip"])
        with self.assertRaisesRegex(catalog.CatalogError, "nonblank"):
            catalog.retrieve("directions", query="  ")

    def test_structured_tags_compose_across_compatibility_fields(self):
        result = catalog.retrieve("sections", required_tags=["loud-flat-poster", "features"], limit=25)
        self.assertGreater(result["total"], 0)
        for item in result["records"]:
            self.assertEqual(item["role"], "features")
            full = catalog.retrieve("sections", ids=[item["id"]])["records"][0]
            self.assertIn("loud-flat-poster", full["direction_ids"])
        types = catalog.retrieve("types", required_tags=["CONDENSED-HEAVY"])
        self.assertGreater(types["total"], 0)
        self.assertTrue(all(r["type_class"] == "condensed-heavy" for r in types["records"]))

    def test_mode_filter_keeps_page_blueprints_out_of_operate(self):
        page = catalog.retrieve("heroes", mode="operate")
        self.assertEqual(page["returned"], 0)
        self.assertIn("scope_note", page)
        self.assertEqual(catalog.retrieve("app-shells", mode="operate")["total"], 5)
        self.assertIn("scope_note", catalog.retrieve("directions", mode="read"))

    def test_show_is_explicit_full_data_in_requested_order(self):
        names = ["hero-object", "name-as-monument"]
        result = catalog.retrieve("directions", ids=names)
        self.assertEqual([r["id"] for r in result["records"]], names)
        self.assertTrue(all("grammar" in r and "composition" in r["grammar"] for r in result["records"]))
        self.assertIsNone(result["next_offset"])

    def test_unresolved_source_lead_is_visible_not_fabricated(self):
        result = catalog.retrieve("directions", ids=["contact-sheet"])
        self.assertEqual(result["unresolved_references"][0]["target_id"], "opl-gunes-atakan-peksen")
        with self.assertRaisesRegex(catalog.CatalogError, "Unknown sites"):
            catalog.retrieve("sites", ids=["opl-gunes-atakan-peksen"])

    def test_font_markup_and_scores_are_not_default_instructions(self):
        types = catalog.load("types")["records"]
        for row in types:
            for role in ("display_font", "text_font"):
                self.assertNotIn("css", row[role])
                self.assertTrue(all(url.startswith("https://") for url in row[role]["discovery_urls"]))
        summaries = catalog.retrieve("sites")["records"]
        self.assertTrue(all("source_reported_score" not in row for row in summaries))
        full = catalog.retrieve("sites", ids=[summaries[0]["id"]])["records"][0]
        self.assertIn("source_reported_score", full)
        self.assertIn("source_url", full)

    def test_limit_and_show_bounds_reject_invalid_requests(self):
        for kwargs in ({"limit": 0}, {"limit": 26}, {"offset": -1}, {"mode": "invented"}):
            with self.assertRaises(catalog.CatalogError):
                catalog.retrieve("directions", **kwargs)
        for names in ([], ["hero-object", "hero-object"], ["a", "b", "c", "d"]):
            with self.assertRaisesRegex(catalog.CatalogError, "one to three"):
                catalog.retrieve("directions", ids=names)

    def test_fixed_kinds_and_ids_do_not_become_paths(self):
        with self.assertRaisesRegex(catalog.CatalogError, "Unknown kind"):
            catalog.load("../../manifest")
        with self.assertRaisesRegex(catalog.CatalogError, "Unknown directions"):
            catalog.retrieve("directions", ids=["../../manifest"])
        result = self.cli("list", "directions", "--catalog-root", "/tmp")
        self.assertNotEqual(result.returncode, 0)

    def test_absolute_cli_is_portable_read_only_and_does_not_execute_query(self):
        with tempfile.TemporaryDirectory() as directory:
            cwd = Path(directory)
            sentinel = cwd / "keep.txt"
            sentinel.write_text("untouched", encoding="utf-8")
            before = {str(p.relative_to(cwd)): p.read_bytes() for p in cwd.rglob("*") if p.is_file()}
            result = self.cli("list", "types", "--limit", "1", cwd=cwd)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads(result.stdout)["returned"], 1)
            literal = self.cli("find", "directions", "$(touch injected)", cwd=cwd)
            self.assertEqual(literal.returncode, 0, literal.stderr)
            self.assertEqual(json.loads(literal.stdout)["returned"], 0)
            after = {str(p.relative_to(cwd)): p.read_bytes() for p in cwd.rglob("*") if p.is_file()}
            self.assertEqual(before, after)

    def test_cli_returns_machine_readable_data_or_clear_error(self):
        result = self.cli("find", "types", "grotesk", "--limit", "2")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["returned"], 2)
        unknown = self.cli("show", "types", "missing-font-id")
        self.assertEqual(unknown.returncode, 1)
        self.assertIn("Unknown types", json.loads(unknown.stderr)["error"])
        self.assertNotIn("Traceback", unknown.stderr)

    def test_cli_is_lossless_through_an_ascii_pipe(self):
        launcher = ("import runpy,sys; sys.stdout.reconfigure(encoding='ascii'); "
                    "sys.stderr.reconfigure(encoding='ascii'); "
                    "path=sys.argv[1]; sys.argv=sys.argv[1:]; "
                    "runpy.run_path(path,run_name='__main__')")
        result = subprocess.run([sys.executable, "-c", launcher, str(SCRIPT),
                                 "show", "directions", "name-as-monument"], capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(result.stdout.isascii())
        value = json.loads(result.stdout)
        self.assertIn("88–100%", value["records"][0]["grammar"]["composition"])

    def test_duplicate_ids_and_missing_typed_fields_are_rejected(self):
        data = copy.deepcopy(catalog.load("types"))
        data["records"].append(copy.deepcopy(data["records"][0]))
        with self.assertRaisesRegex(catalog.CatalogError, "Duplicate"):
            catalog.validate_payload(data, "types")
        data = copy.deepcopy(catalog.load("types"))
        del data["records"][0]["display_font"]["family"]
        with self.assertRaisesRegex(catalog.CatalogError, "font metadata"):
            catalog.validate_payload(data, "types")
        direction = copy.deepcopy(catalog.load("directions"))
        direction["records"][0]["grammar"].pop("composition")
        with self.assertRaisesRegex(catalog.CatalogError, "Incomplete candidate grammar"):
            catalog.validate_payload(direction, "directions")

    def test_discovery_pointers_are_web_urls_not_execution_schemes(self):
        data = copy.deepcopy(catalog.load("sites"))
        data["records"][0]["source_url"] = "javascript:alert(1)"
        with self.assertRaisesRegex(catalog.CatalogError, "discovery URL"):
            catalog.validate_payload(data, "sites")
        self.assertFalse(catalog.discovery_url("https://["))
        font = copy.deepcopy(catalog.load("types"))
        font["records"][0]["display_font"]["discovery_urls"] = ["file:///private/font.ttf"]
        with self.assertRaisesRegex(catalog.CatalogError, "font discovery"):
            catalog.validate_payload(font, "types")

    def test_invalid_json_and_manifest_filenames_fail_without_traversal(self):
        folder = self.copied_catalog()
        (folder / "types.json").write_text("not JSON", encoding="utf-8")
        with mock.patch.object(catalog, "CATALOG_DIR", folder):
            with self.assertRaisesRegex(catalog.CatalogError, "Cannot read types.json"):
                catalog.load("types")
        path = folder / "manifest.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["datasets"]["types"]["file"] = "../../secret.json"
        path.write_text(json.dumps(data), encoding="utf-8")
        with mock.patch.object(catalog, "CATALOG_DIR", folder):
            with self.assertRaisesRegex(catalog.CatalogError, "Invalid manifest entry"):
                catalog.load("types")

    def test_semantic_data_drift_invalidates_receipt(self):
        folder = self.copied_catalog()
        path = folder / "palettes.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["records"][0]["roles"]["ink"] = "#123456"
        path.write_text(json.dumps(data), encoding="utf-8")
        with mock.patch.object(catalog, "CATALOG_DIR", folder):
            with self.assertRaisesRegex(catalog.CatalogError, "content differs"):
                catalog.load("palettes")

    def test_checkout_line_endings_do_not_invalidate_semantic_receipt(self):
        folder = self.copied_catalog()
        path = folder / "palettes.json"
        path.write_bytes(path.read_bytes().replace(b"\n", b"\r\n"))
        with mock.patch.object(catalog, "CATALOG_DIR", folder):
            self.assertEqual(len(catalog.load("palettes")["records"]), 56)

    def test_new_dangling_reference_must_be_declared(self):
        folder = self.copied_catalog()
        data = json.loads((folder / "sections.json").read_text(encoding="utf-8"))
        data["records"][0]["direction_ids"].append("missing-direction")
        self.update_canonical_receipt(folder, "sections", data)
        with mock.patch.object(catalog, "CATALOG_DIR", folder):
            with self.assertRaisesRegex(catalog.CatalogError, "Cross-references differ"):
                catalog.validate_all()

    def test_output_size_guard_fails_instead_of_emitting_truncated_json(self):
        with mock.patch.object(catalog, "MAX_OUTPUT_BYTES", 100):
            with mock.patch("sys.stdout") as out, mock.patch("sys.stderr") as err:
                self.assertEqual(catalog.main(["show", "directions", "hero-object"]), 1)
                out.write.assert_not_called()
                self.assertIn("Response exceeds", "".join(str(call.args[0]) for call in err.write.call_args_list))


if __name__ == "__main__":
    unittest.main()
