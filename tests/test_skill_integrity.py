"""Zero-dependency integrity and optional A-Lang verification tests for architect-skill."""

from __future__ import annotations

import json
import pathlib
import re
import shutil
import subprocess
import unittest


REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL_MD = REPO_ROOT / "skills" / "architect" / "SKILL.md"
DELIVERY_GATE_ALANG = REPO_ROOT / "skills" / "architect" / "specs" / "delivery_gate.alang"
AGY_PLUGIN_JSON = REPO_ROOT / "plugin.json"
CLAUDE_PLUGIN_JSON = REPO_ROOT / ".claude-plugin" / "plugin.json"

ALLOWED_AGY_PLUGIN_FIELDS = frozenset(
    {
        "name",
        "displayName",
        "version",
        "description",
        "logo",
        "suggestedPrompts",
        "author",
        "homepage",
        "repository",
        "disabled",
    }
)


class TestSkillAndPluginIntegrity(unittest.TestCase):
    def test_required_files_exist(self) -> None:
        required = [
            REPO_ROOT / "README.md",
            REPO_ROOT / "docs" / "translations" / "README.zh-TW.md",
            REPO_ROOT / "docs" / "BENCHMARKS.md",
            REPO_ROOT / "LICENSE",
            REPO_ROOT / "LICENSE-MIT",
            REPO_ROOT / "NOTICE",
            AGY_PLUGIN_JSON,
            CLAUDE_PLUGIN_JSON,
            SKILL_MD,
            DELIVERY_GATE_ALANG,
        ]
        for path in required:
            self.assertTrue(path.is_file(), f"Missing required file: {path}")

    def test_antigravity_plugin_json_schema(self) -> None:
        data = json.loads(AGY_PLUGIN_JSON.read_text(encoding="utf-8"))
        unknown = set(data.keys()) - ALLOWED_AGY_PLUGIN_FIELDS
        self.assertEqual(unknown, set(), f"Unknown top-level plugin.json fields: {unknown}")
        self.assertEqual(data["name"], "architect-skill")
        self.assertIn("description", data)
        self.assertLessEqual(len(data.get("suggestedPrompts", [])), 3)

    def test_claude_plugin_json_schema(self) -> None:
        data = json.loads(CLAUDE_PLUGIN_JSON.read_text(encoding="utf-8"))
        self.assertEqual(data["name"], "architect-skill")
        self.assertEqual(data["skills"], "./skills")

    def test_skill_frontmatter_and_portability(self) -> None:
        text = SKILL_MD.read_text(encoding="utf-8")
        m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
        self.assertIsNotNone(m, "SKILL.md must begin with YAML frontmatter")
        fm = m.group(1)
        self.assertIn("name: architect", fm)
        self.assertIn("disable-model-invocation: true", fm)
        self.assertIn("icon: architecture", fm)

        # Ensure zero hardcoded user-specific paths across the repository.
        forbidden_patterns = [r"C:\\Users\\", r"/Users/", r"JL\.Lai"]
        for path in [SKILL_MD, DELIVERY_GATE_ALANG, REPO_ROOT / "README.md", REPO_ROOT / "docs" / "BENCHMARKS.md"]:
            content = path.read_text(encoding="utf-8")
            for pat in forbidden_patterns:
                self.assertIsNone(
                    re.search(pat, content),
                    f"Hardcoded local path pattern {pat!r} found in {path}",
                )

        # Verify relative link to delivery_gate.alang resolves cleanly.
        self.assertIn("specs/delivery_gate.alang", text)
        self.assertTrue((SKILL_MD.parent / "specs" / "delivery_gate.alang").is_file())

    def test_delivery_gate_alang_structure(self) -> None:
        src = DELIVERY_GATE_ALANG.read_text(encoding="utf-8")
        for expected in (
            '(module "architect_delivery_gate")',
            "(rule code_delivery_gate",
            "(rule sys_design_gate",
            "(rule agent_mutation_precheck",
            "(flow agent_mutation_gate",
            "E_MUST_RUN_TESTS",
        ):
            self.assertIn(expected, src)

    @unittest.skipUnless(shutil.which("alang") is not None, "alang CLI not installed (optional)")
    def test_optional_alang_z3_check_and_vm_execution(self) -> None:
        check_res = subprocess.run(
            ["alang", "check", str(DELIVERY_GATE_ALANG), "--z3", "--strict"],
            capture_output=True,
            text=True,
            timeout=30,
        )
        self.assertEqual(
            check_res.returncode,
            0,
            f"alang check failed:\nSTDOUT:\n{check_res.stdout}\nSTDERR:\n{check_res.stderr}",
        )

        # Verify code_delivery_gate rejects untested delivery when exec env exists
        fail_payload = json.dumps(
            {
                "has_exec_env": True,
                "tests_executed": False,
                "tests_passed": False,
                "placeholder_count": 0,
                "boundary_guards_checked": True,
            }
        )
        run_fail = subprocess.run(
            [
                "alang",
                "run",
                str(DELIVERY_GATE_ALANG),
                "--unit",
                "code_delivery_gate",
                "--input",
                fail_payload,
                "--exit-zero",
            ],
            capture_output=True,
            text=True,
            timeout=15,
        )
        self.assertEqual(run_fail.returncode, 0, run_fail.stderr)
        fail_out = json.loads(run_fail.stdout)
        self.assertFalse(fail_out["ok"])
        self.assertIn("E_MUST_RUN_TESTS", fail_out["errors"])

        # Verify code_delivery_gate passes when tests ran and passed
        pass_payload = json.dumps(
            {
                "has_exec_env": True,
                "tests_executed": True,
                "tests_passed": True,
                "placeholder_count": 0,
                "boundary_guards_checked": True,
            }
        )
        run_pass = subprocess.run(
            [
                "alang",
                "run",
                str(DELIVERY_GATE_ALANG),
                "--unit",
                "code_delivery_gate",
                "--input",
                pass_payload,
                "--exit-zero",
            ],
            capture_output=True,
            text=True,
            timeout=15,
        )
        self.assertEqual(run_pass.returncode, 0, run_pass.stderr)
        pass_out = json.loads(run_pass.stdout)
        self.assertTrue(pass_out["ok"])


if __name__ == "__main__":
    unittest.main()
