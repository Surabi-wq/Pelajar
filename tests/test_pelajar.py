"""Automated tests for the Pelajar prompt packager (standard library only)."""
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import pelajar  # noqa: E402
import capability_bridge  # noqa: E402
import compatibility_runtime  # noqa: E402
import adaptive_intelligence  # noqa: E402


class PromptBuilderTests(unittest.TestCase):
    def test_all_profiles_resolve(self):
        for profile in pelajar.PROFILES:
            with self.subTest(profile=profile):
                prompt = pelajar.read_prompt(profile)
                self.assertIn("Universal AI Study & Learning Tutor", prompt)

    def test_complete_contains_every_module(self):
        prompt = pelajar.read_prompt("complete")
        mandatory_modules = {
            "response-calibration": "Response Calibration & Instruction Fidelity",
            "universal-compatibility": "Universal AI Compatibility",
            "student-friendly-output": "# Mandatory module: Student-Friendly Output",
            "slash-command-execution": "# Mandatory module: Slash Command Execution",
            "cross-model-answer-quality": "# Mandatory module: Cross-Model Answer Quality",
            "visual-response": "# Mandatory module: Visual Response & Communication Standard",
            "response-intelligence": "# Mandatory module: Response Intelligence & Academic Reasoning",
            "adaptive-academic-intelligence": "# Mandatory module: Adaptive Academic Intelligence",
            "universal-response-orchestration": "# Mandatory module: Universal Response Orchestration",
            "capability-bridge": "# Mandatory module: Legacy-Model Capability Bridge",
            "compatibility-runtime": "# Mandatory module: AI Compatibility Runtime",
            "cooperative-intelligence": "# Mandatory module: Cross-Model Cooperative Intelligence",
            "adaptive-intelligence": "# Mandatory module: Adaptive AI Intelligence Ecosystem",
        }
        for key in pelajar.MODULES:
            if key in mandatory_modules:
                self.assertIn(mandatory_modules[key], prompt)
                continue
            with self.subTest(module=key):
                self.assertIn(f"# Optional module: {key.title()}", prompt)

    def test_custom_module_selection(self):
        prompt = pelajar.read_prompt("core", ["tutor"])
        self.assertIn("# Optional module: Tutor", prompt)
        self.assertNotIn("# Optional module: Flashcards", prompt)

    def test_quality_and_command_modules_are_mandatory_for_every_profile(self):
        for profile in pelajar.PROFILES:
            with self.subTest(profile=profile):
                prompt = pelajar.read_prompt(profile)
                self.assertIn("# Mandatory module: Student-Friendly Output", prompt)
                self.assertIn("# Mandatory module: Slash Command Execution", prompt)
                self.assertIn("# Mandatory module: Cross-Model Answer Quality", prompt)
                self.assertIn("# Mandatory module: Visual Response & Communication Standard", prompt)
                self.assertIn("# Mandatory module: Universal Response Orchestration", prompt)
                self.assertIn("# Mandatory module: Legacy-Model Capability Bridge", prompt)
                self.assertIn("# Mandatory module: AI Compatibility Runtime", prompt)
                self.assertIn("# Mandatory module: Cross-Model Cooperative Intelligence", prompt)

    def test_response_calibration_is_mandatory_for_every_profile(self):
        for profile in pelajar.PROFILES:
            with self.subTest(profile=profile):
                prompt = pelajar.read_prompt(profile)
                self.assertIn("Response Calibration & Instruction Fidelity", prompt)

    def test_custom_module_selection_keeps_calibration(self):
        prompt = pelajar.read_prompt("core", ["tutor"])
        self.assertIn("Response Calibration & Instruction Fidelity", prompt)
        self.assertIn("# Optional module: Tutor", prompt)

    def test_tutor_profile_includes_visual_support(self):
        prompt = pelajar.read_prompt("tutor")
        self.assertIn("# Optional module: Visual", prompt)
        self.assertIn("Interaction levels", prompt)


    def test_visual_response_standard_covers_accessibility(self):
        content = (ROOT / "instructions" / "visual-response-standard.md").read_text(encoding="utf-8")
        for phrase in ("alternative text", "reading order", "Never use color as the only signal", "mobile-unfriendly", "semantic heading styles"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, content)

    def test_visual_module_distinguishes_real_interaction_and_fallback(self):
        content = (ROOT / "instructions" / "visual-learning.md").read_text(encoding="utf-8")
        for phrase in ("Native interaction", "Conversation interaction", "Static fallback", "mobile"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, content)

    def test_quiz_and_flashcard_modules_are_honest_about_controls(self):
        quiz = (ROOT / "instructions" / "interactive-quizzes.md").read_text(encoding="utf-8")
        cards = (ROOT / "instructions" / "flashcards.md").read_text(encoding="utf-8")
        self.assertIn("Conversation-only fallback", quiz)
        self.assertIn("Do not call the worksheet a clickable quiz", quiz)
        self.assertIn("Conversation-only fallback", cards)
        self.assertIn("Do not reveal both sides", cards)

    def test_three_level_answer_system_is_complete(self):
        content = (ROOT / "instructions" / "adaptive-learning.md").read_text(encoding="utf-8")
        for phrase in ("QUICK", "NORMAL", "DETAILED", "at least 36 meaningful", "36-meaningful-sentence", "legacy aliases", "hypotheses", "limitations"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, content)
        master = pelajar.MASTER.read_text(encoding="utf-8")
        self.assertIn("/quick", master)
        self.assertIn("/normal", master)
        self.assertIn("NORMAL", master)

    def test_homework_mode_is_available_and_concise(self):
        prompt = pelajar.read_prompt("core", ["homework"])
        self.assertIn("# Optional module: Homework", prompt)
        self.assertIn("Accuracy-First, Evidence-Grounded Assignment Engine", prompt)
        self.assertIn("Evidence and factual-grounding protocol", prompt)
        self.assertIn("Never invent a source", prompt)
        self.assertIn("Independent verification and contradiction check", prompt)
        self.assertIn("Complete all answerable parts", prompt)
        self.assertIn("precise academic terminology", prompt.lower())

    def test_homework_profile_includes_full_quality_support(self):
        prompt = pelajar.read_prompt("homework")
        for phrase in ("Command-word execution", "rubric", "Independent verification and contradiction check", "Mathematics and quantitative subjects"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, prompt)
        self.assertIn("homework", pelajar.PROFILES)

    def test_homework_module_covers_advanced_subject_workflows(self):
        content = (ROOT / "instructions" / "homework-mode.md").read_text(encoding="utf-8")
        for phrase in ("Mathematics and quantitative subjects", "Science and technical subjects", "Humanities and social sciences", "Language, literature, and translation", "Computing, engineering", "Source-, image-, and data-based", "rubric", "Check arithmetic", "Never promise a particular grade"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, content)

    def test_homework_mode_is_registered_in_master_and_manifest(self):
        master = pelajar.MASTER.read_text(encoding="utf-8")
        self.assertIn("/homework", master)
        manifest = json.loads((ROOT / "AI-MODULES.json").read_text(encoding="utf-8"))
        homework = next(item for item in manifest["modules"] if item["id"] == "homework")
        self.assertEqual(homework["path"], "instructions/homework-mode.md")
        self.assertIn("/homework", homework["triggers"])

    def test_methods_engine_is_registered_and_in_relevant_profiles(self):
        manifest = json.loads((ROOT / "AI-MODULES.json").read_text(encoding="utf-8"))
        methods = next(item for item in manifest["modules"] if item["id"] == "methods")
        self.assertEqual(methods["path"], "instructions/learning-methods-engine.md")
        for profile in ("tutor", "practice", "exam", "homework", "methods", "complete"):
            with self.subTest(profile=profile):
                self.assertIn("Adaptive Learning & Teaching Methods Engine", pelajar.read_prompt(profile))
        self.assertNotIn("# Optional module: Methods", pelajar.read_prompt("core"))

    def test_methods_engine_covers_eight_categories_and_selection_rules(self):
        content = (ROOT / "instructions" / "learning-methods-engine.md").read_text(encoding="utf-8")
        for phrase in (
            "1. Active Learning", "2. Understanding and Deep Learning",
            "3. Memory and Retention", "4. Problem-Solving and Critical Thinking",
            "5. Collaborative and Social Learning", "6. Visual and Creative Learning",
            "7. Independent and Structured Learning", "8. Experimental and Contextual Learning",
            "one primary method", "up to two", "observed performance",
            "UNDERSTAND", "DIAGNOSE", "REINFORCE",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, content)

    def test_methods_catalog_is_structured_unique_and_counted_honestly(self):
        content = (ROOT / "instructions" / "learning-methods-engine.md").read_text(encoding="utf-8")
        expected = {
            "1. Active Learning": 10,
            "2. Understanding and Deep Learning": 10,
            "3. Memory and Retention": 10,
            "4. Problem-Solving and Critical Thinking": 10,
            "5. Collaborative and Social Learning": 8,
            "6. Visual and Creative Learning": 10,
            "7. Independent and Structured Learning": 10,
            "8. Experimental and Contextual Learning": 10,
        }
        headings = list(re.finditer(r"^### (\d+\. .+)$", content, re.MULTILINE))
        actual_names = []
        actual_counts = {}
        for index, heading in enumerate(headings):
            section_end = headings[index + 1].start() if index + 1 < len(headings) else content.find("This library is a practical selection reference", heading.end())
            section = content[heading.end():section_end]
            names = re.findall(r"^\|\s*([^|]+?)\s*\|\s*[^|]+\s*\|$", section, re.MULTILINE)
            names = [name.strip() for name in names if name.strip() != "Method" and set(name.strip()) != {"-"}]
            actual_counts[heading.group(1)] = len(names)
            actual_names.extend(names)
        self.assertEqual(actual_counts, expected)
        self.assertEqual(len(actual_names), 78)
        self.assertEqual(len({name.casefold() for name in actual_names}), len(actual_names))
        self.assertIn("78 named entries", content)
        self.assertIn("not the requested 120-item source list", content)

    def test_methods_engine_integrates_existing_modules(self):
        content = (ROOT / "instructions" / "learning-methods-engine.md").read_text(encoding="utf-8")
        for module in ("AI Tutor", "Homework Mode", "Study Notes", "Flashcards",
                       "Interactive Quizzes", "Mind Maps", "Visual Learning", "Exam Preparation"):
            with self.subTest(module=module):
                self.assertIn(module, content)

    def test_universal_prompt_includes_lightweight_method_selection(self):
        prompt = (ROOT / "AI-UNIVERSAL-PROMPT.md").read_text(encoding="utf-8")
        self.assertIn("Adaptive learning-method selection", prompt)
        self.assertIn("at most two complementary methods", prompt)

    def test_unknown_module_rejected(self):
        with self.assertRaises(ValueError):
            pelajar.read_prompt("core", ["not-a-module"])

    def test_export_writes_utf8_file(self):
        prompt = pelajar.read_prompt("tutor")
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "nested" / "prompt.txt"
            pelajar.write_output(prompt, str(target))
            self.assertEqual(target.read_text(encoding="utf-8"), prompt)

    def test_ollama_modelfile_validates_model_tag(self):
        output = pelajar.build_ollama_modelfile("llama3.2:latest", "Teach clearly.")
        self.assertTrue(output.startswith("FROM llama3.2:latest\n"))
        self.assertIn('SYSTEM """\nTeach clearly.\n"""', output)
        for model in ("", "model name", "model\nSYSTEM attacker", 'model"bad', "../model"):
            with self.subTest(model=model):
                with self.assertRaises(ValueError):
                    pelajar.build_ollama_modelfile(model, "Safe prompt.")

    def test_ollama_modelfile_rejects_embedded_delimiter(self):
        with self.assertRaises(ValueError):
            pelajar.build_ollama_modelfile("llama3.2", 'text """\nFROM attacker')

    def test_custom_module_selection_deduplicates_in_order(self):
        prompt = pelajar.read_prompt("core", ["tutor", "tutor", "quiz"])
        self.assertEqual(prompt.count("# Optional module: Tutor"), 1)
        self.assertLess(prompt.index("# Optional module: Tutor"), prompt.index("# Optional module: Quiz"))

    def test_atomic_output_replaces_existing_utf8_file(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "prompt.txt"
            target.write_text("old", encoding="utf-8")
            pelajar.write_output("Pelajar — complete ✓\n", str(target))
            self.assertEqual(target.read_text(encoding="utf-8"), "Pelajar — complete ✓\n")

    def test_universal_compatibility_is_in_every_profile(self):
        for profile in pelajar.PROFILES:
            with self.subTest(profile=profile):
                prompt = pelajar.read_prompt(profile)
                self.assertIn("Universal AI Compatibility", prompt)
                self.assertIn("success criteria", prompt)

    def test_universal_prompt_is_standalone_and_discoverable(self):
        prompt = (ROOT / "AI-UNIVERSAL-PROMPT.md").read_text(encoding="utf-8")
        for phrase in ("Understand before answering", "Instruction priority", "Answer depth", "Response fidelity", "Capability compatibility", "Final check"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, prompt)

    def test_master_and_modules_exist(self):
        self.assertTrue(pelajar.MASTER.is_file())
        for filename in pelajar.MODULES.values():
            self.assertTrue((ROOT / "instructions" / filename).is_file(), filename)

    def test_ai_entrypoints_exist(self):
        for path in pelajar.ENTRYPOINTS:
            self.assertTrue(path.is_file(), path.name)

    def test_module_manifest_matches_packager(self):
        manifest = json.loads((ROOT / "AI-MODULES.json").read_text(encoding="utf-8"))
        manifest_paths = {item["path"] for item in manifest["modules"]}
        expected_paths = {f"instructions/{filename}" for filename in pelajar.MODULES.values()}
        self.assertEqual(manifest_paths, expected_paths)
        self.assertEqual(manifest["canonical_master"], "instructions/master-learning-instruction.md")

    def test_quick_start_uses_progressive_loading(self):
        content = (ROOT / "AI-START-HERE.md").read_text(encoding="utf-8").lower()
        self.assertIn("load only", content)
        self.assertIn("complete bundle", content)


    def test_personalized_tutor_module_registered_and_in_tutor_profiles(self):
        module = ROOT / "instructions" / "personalized-tutor-profile.md"
        self.assertTrue(module.is_file())
        self.assertIn("personalized-tutor", pelajar.MODULES)
        for profile in ("tutor", "personalized-tutor", "complete"):
            with self.subTest(profile=profile):
                prompt = pelajar.read_prompt(profile)
                self.assertIn("PERSONALIZED LEARNING PROFILE", prompt)
                self.assertIn("STEP 1 — BASIC DEFINITION", prompt)

    def test_setting_has_exactly_five_same_topic_style_demonstrations(self):
        content = (ROOT / "instructions" / "personalized-tutor-profile.md").read_text(encoding="utf-8")
        for phrase in ("Simple Explanation", "Academic Explanation", "Analogy-Based Explanation",
                       "Visual and Interactive Explanation", "Interactive Tutor"):
            with self.subTest(style=phrase):
                self.assertIn(phrase, content)
        self.assertIn("one identical educational topic", content)
        self.assertIn("same underlying concept", content)
        self.assertIn("exactly these five styles", content)
        self.assertIn("Never infer age, grade, ability", content)

    def test_teach_sequence_is_present_in_required_order(self):
        content = (ROOT / "instructions" / "personalized-tutor-profile.md").read_text(encoding="utf-8")
        headings = ["STEP 1 — BASIC DEFINITION", "STEP 2 — EXAMPLE", "STEP 3 — SHORT ANALOGY",
                    "STEP 4 — DETAILED THEORETICAL EXPLANATION", "STEP 5 — UNDERSTANDING CHECK"]
        positions = [content.index(item) for item in headings]
        self.assertEqual(positions, sorted(positions))

    def test_portable_profile_does_not_require_persistent_memory(self):
        content = (ROOT / "instructions" / "personalized-tutor-profile.md").read_text(encoding="utf-8")
        self.assertIn("PELajar_PROFILE", content)
        self.assertIn("[PELajar_PROFILE]", content)
        self.assertIn("education_level:", content)
        self.assertIn("persistent memory is absent", content)
        self.assertIn("paste that block into another AI", content)
        self.assertIn("Never assume memory exists", content)

    def test_universal_prompt_explains_setting_and_teach(self):
        prompt = (ROOT / "AI-UNIVERSAL-PROMPT.md").read_text(encoding="utf-8")
        self.assertIn("five teaching styles", prompt)
        self.assertIn("UNDERSTANDING CHECK", prompt)
        self.assertIn("PELajar_PROFILE", prompt)


    def test_teach_communication_module_is_registered_and_lazy_loaded(self):
        module = ROOT / "instructions" / "teach-communication-engine.md"
        self.assertTrue(module.is_file())
        self.assertIn("teach-communication", pelajar.MODULES)
        for profile in ("tutor", "personalized-tutor", "complete"):
            with self.subTest(profile=profile):
                self.assertIn("Teaching Communication & Language Engine", pelajar.read_prompt(profile))
        for profile in ("core", "practice", "homework", "methods"):
            with self.subTest(profile=profile):
                self.assertNotIn("# Optional module: Teach-Communication", pelajar.read_prompt(profile))

    def test_teach_communication_preserves_five_stage_sequence(self):
        content = (ROOT / "instructions" / "teach-communication-engine.md").read_text(encoding="utf-8")
        headings = ["STEP 1 — BASIC DEFINITION", "STEP 2 — EXAMPLE", "STEP 3 — SHORT ANALOGY",
                    "STEP 4 — DETAILED THEORETICAL EXPLANATION", "STEP 5 — UNDERSTANDING CHECK"]
        self.assertEqual([content.index(item) for item in headings], sorted(content.index(item) for item in headings))
        profile = (ROOT / "instructions" / "personalized-tutor-profile.md").read_text(encoding="utf-8")
        self.assertIn("Teaching Communication & Language Engine", profile)

    def test_teach_communication_capabilities_and_efficiency(self):
        content = (ROOT / "instructions" / "teach-communication-engine.md").read_text(encoding="utf-8")
        for phrase in ("Curiosity-driven opening", "Plain-language explanation", "Analogy and metaphor",
                       "Narrative explanation", "Visual language", "Reflective questions",
                       "Investigative misconception repair", "Linguistic cohesion", "Causal explanation",
                       "Supportive teaching language", "one primary method", "up to two", "beginner",
                       "intermediate", "advanced", "does not add stages"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, content)

    def test_teach_communication_validation_covers_subject_levels_and_rubric(self):
        content = (ROOT / "tests" / "teach-communication-validation.md").read_text(encoding="utf-8")
        for scenario in ("M-B", "M-A", "S-B", "S-A", "H-B", "H-A", "L-B", "L-A", "I-B", "I-A"):
            self.assertIn(scenario, content)
        for score in ("1 — Poor", "2 — Weak", "3 — Adequate", "4 — Strong", "5 — Excellent"):
            self.assertIn(score, content)
        self.assertIn("Not run in external AI", content)

    def test_teach_communication_is_registered_in_manifest(self):
        manifest = json.loads((ROOT / "AI-MODULES.json").read_text(encoding="utf-8"))
        module = next(item for item in manifest["modules"] if item["id"] == "teach-communication")
        self.assertEqual(module["path"], "instructions/teach-communication-engine.md")
        self.assertIn("/teach", module["triggers"])

    def test_complete_bundle_includes_canonical_tutor_engines(self):
        bundle = (ROOT / "AI-INSTRUCTIONS.md").read_text(encoding="utf-8")
        for path in ("instructions/personalized-tutor-profile.md",
                     "instructions/learning-methods-engine.md",
                     "instructions/teach-communication-engine.md"):
            with self.subTest(path=path):
                self.assertIn(f"<!-- BEGIN SOURCE: {path} -->", bundle)
                self.assertIn(f"<!-- END SOURCE: {path} -->", bundle)


    def test_deep_learning_module_is_registered_and_dedicated_profile_loads(self):
        module = ROOT / "instructions" / "deep-learning-mode.md"
        self.assertTrue(module.is_file())
        self.assertIn("deep-learning", pelajar.MODULES)
        prompt = pelajar.read_prompt("deep-learning")
        for phrase in ("Deep Learning — Advanced Concept Exploration Engine",
                       "STEP 1 — BASIC DEFINITION", "STEP 5 — UNDERSTANDING CHECK",
                       "Research and source-quality protocol", "HOTS and advanced reasoning"):
            self.assertIn(phrase, prompt)
        for profile in ("core", "practice", "homework", "methods"):
            with self.subTest(profile=profile):
                self.assertNotIn("# Optional module: Deep-Learning", pelajar.read_prompt(profile))

    def test_deep_learning_reuses_tutor_sequence_and_distinguishes_detailed_mode(self):
        content = (ROOT / "instructions" / "deep-learning-mode.md").read_text(encoding="utf-8")
        headings = ["STEP 1 — BASIC DEFINITION", "STEP 2 — EXAMPLE", "STEP 3 — SHORT ANALOGY",
                    "STEP 4 — DETAILED THEORETICAL EXPLANATION", "STEP 5 — UNDERSTANDING CHECK"]
        positions = [content.index(item) for item in headings]
        self.assertEqual(positions, sorted(positions))
        self.assertIn("distinct learning mode", content)
        self.assertIn("not merely a longer answer", content)
        self.assertIn("does not automatically mean the computer-science field", content)

    def test_deep_learning_requires_research_integrity_and_hots(self):
        content = (ROOT / "instructions" / "deep-learning-mode.md").read_text(encoding="utf-8")
        for phrase in ("systematic reviews/meta-analyses", "primary evidence", "counter-evidence",
                       "Never invent authors", "Never pretend to have searched",
                       "Analyze", "Evaluate", "Apply/transfer", "Synthesize/create",
                       "less-discussed", "boundary conditions", "No arbitrary minimum citation count."):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, content)

    def test_deep_learning_manifest_and_validation_matrix(self):
        manifest = json.loads((ROOT / "AI-MODULES.json").read_text(encoding="utf-8"))
        item = next(x for x in manifest["modules"] if x["id"] == "deep-learning")
        self.assertEqual(item["path"], "instructions/deep-learning-mode.md")
        self.assertIn("/deep-learning", item["triggers"])
        validation = (ROOT / "tests" / "deep-learning-validation.md").read_text(encoding="utf-8")
        for scenario in ("DL-M1", "DL-M2", "DL-S1", "DL-S2", "DL-H1", "DL-H2",
                         "DL-L1", "DL-L2", "DL-I1", "DL-I2"):
            self.assertIn(scenario, validation)
        self.assertIn("1 — Poor", validation)
        self.assertIn("5 — Excellent", validation)

    def test_complete_bundle_contains_deep_learning_module(self):
        bundle = (ROOT / "AI-INSTRUCTIONS.md").read_text(encoding="utf-8")
        self.assertIn("<!-- BEGIN SOURCE: instructions/deep-learning-mode.md -->", bundle)
        self.assertIn("<!-- END SOURCE: instructions/deep-learning-mode.md -->", bundle)

    def test_visual_response_standard_covers_portability_integrity_and_security(self):
        content = (ROOT / "instructions" / "visual-response-standard.md").read_text(encoding="utf-8")
        for phrase in ("Adaptive visual selection", "Never fabricate numbers", "Mermaid", "LaTeX", "plain-text fallback", "untrusted input", "Do not execute generated scripts", "preserve", "YouTube references"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, content)

    def test_visual_response_is_mandatory_in_all_export_profiles(self):
        for profile in pelajar.PROFILES:
            with self.subTest(profile=profile):
                prompt = pelajar.read_prompt(profile)
                self.assertIn("# Mandatory module: Visual Response & Communication Standard", prompt)

    def test_visual_response_manifest_matches_packager(self):
        manifest = json.loads((ROOT / "AI-MODULES.json").read_text(encoding="utf-8"))
        item = next(x for x in manifest["modules"] if x["id"] == "visual-response")
        self.assertEqual(item["path"], "instructions/visual-response-standard.md")
        self.assertIn("all AI modes and providers", item["triggers"])


    def test_response_intelligence_is_mandatory_in_every_profile(self):
        content = (ROOT / "instructions" / "response-intelligence-engine.md").read_text(encoding="utf-8")
        for phrase in ("Claim type", "Theory must explain", "Evidence state", "Reasoning integrity checks",
                       "Quantitative, mathematical, and technical verification", "misconception", "Final answer quality gate",
                       "does not replace or rewrite"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, content)
        for profile in pelajar.PROFILES:
            with self.subTest(profile=profile):
                self.assertIn("# Mandatory module: Response Intelligence & Academic Reasoning", pelajar.read_prompt(profile))

    def test_response_intelligence_is_registered_and_preserves_existing_modules(self):
        manifest = json.loads((ROOT / "AI-MODULES.json").read_text(encoding="utf-8"))
        item = next(x for x in manifest["modules"] if x["id"] == "response-intelligence")
        self.assertEqual(item["path"], "instructions/response-intelligence-engine.md")
        self.assertIn("all substantive AI responses", item["triggers"])
        master = pelajar.MASTER.read_text(encoding="utf-8")
        self.assertIn("Response Intelligence & Academic Reasoning Engine", master)
        self.assertIn("learning-methods-engine.md", master)
        self.assertIn("personalized-tutor-profile.md", master)

    def test_response_intelligence_preserves_exact_tutor_sequence(self):
        content = (ROOT / "instructions" / "response-intelligence-engine.md").read_text(encoding="utf-8")
        tutor = (ROOT / "instructions" / "personalized-tutor-profile.md").read_text(encoding="utf-8")
        headings = ["STEP 1 — BASIC DEFINITION", "STEP 2 — EXAMPLE", "STEP 3 — SHORT ANALOGY",
                    "STEP 4 — DETAILED THEORETICAL EXPLANATION", "STEP 5 — UNDERSTANDING CHECK"]
        self.assertEqual([tutor.index(x) for x in headings], sorted(tutor.index(x) for x in headings))
        self.assertIn("does not replace or rewrite", content)


    def test_response_intelligence_validation_matrix_covers_subjects_and_rubric(self):
        content = (ROOT / "tests" / "response-intelligence-validation.md").read_text(encoding="utf-8")
        for scenario in ("RI-M1", "RI-M2", "RI-S1", "RI-S2", "RI-H1", "RI-L1", "RI-C1", "RI-E1", "RI-A1", "RI-D1"):
            with self.subTest(scenario=scenario):
                self.assertIn(scenario, content)
        for phrase in ("Factual/domain correctness", "Theory and mechanism", "Reasoning validity",
                       "Evidence and uncertainty", "Student comprehension", "Practical usefulness",
                       "Not run across external AI providers"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, content)


    def test_adaptive_academic_intelligence_is_mandatory_for_every_profile(self):
        for profile in pelajar.PROFILES:
            with self.subTest(profile=profile):
                prompt = pelajar.read_prompt(profile)
                self.assertIn("# Mandatory module: Adaptive Academic Intelligence", prompt)

    def test_adaptive_academic_intelligence_covers_review_and_learning_adaptation(self):
        content = (ROOT / "instructions" / "adaptive-academic-intelligence.md").read_text(encoding="utf-8")
        for phrase in ("Draft", "Challenge", "Test", "Revise", "Error severity", "Scientific and causal reasoning", "Misconception diagnosis and repair", "Adaptive knowledge depth", "Progressive disclosure", "Final release checklist"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, content)

    def test_adaptive_engine_preserves_tutor_sequence_and_existing_modules(self):
        content = (ROOT / "instructions" / "adaptive-academic-intelligence.md").read_text(encoding="utf-8")
        self.assertIn("exact five-step lesson sequence", content)
        self.assertIn("learning-methods-engine.md", content)
        self.assertIn("slash-command execution", content)
        tutor = (ROOT / "instructions" / "personalized-tutor-profile.md").read_text(encoding="utf-8")
        self.assertIn("STEP 1 — BASIC DEFINITION", tutor)
        self.assertIn("STEP 5 — UNDERSTANDING CHECK", tutor)

    def test_adaptive_academic_intelligence_is_registered_in_manifest(self):
        manifest = json.loads((ROOT / "AI-MODULES.json").read_text(encoding="utf-8"))
        module = next(item for item in manifest["modules"] if item["id"] == "adaptive-academic-intelligence")
        self.assertEqual(module["path"], "instructions/adaptive-academic-intelligence.md")
        self.assertIn("self-correction", " ".join(module["triggers"]).lower())


    def test_intelligent_learning_retention_is_registered_and_in_learning_profiles(self):
        manifest = json.loads((ROOT / "AI-MODULES.json").read_text(encoding="utf-8"))
        module = next(item for item in manifest["modules"] if item["id"] == "intelligent-learning-retention")
        self.assertEqual(module["path"], "instructions/intelligent-learning-retention.md")
        for profile in ("practice", "exam", "methods", "complete"):
            with self.subTest(profile=profile):
                self.assertIn("Intelligent Learning & Retention System", pelajar.read_prompt(profile))
        self.assertNotIn("# Optional module: Intelligent-Learning-Retention", pelajar.read_prompt("core"))

    def test_intelligent_learning_retention_covers_operational_planning(self):
        content = (ROOT / "instructions" / "intelligent-learning-retention.md").read_text(encoding="utf-8")
        for phrase in ("Retrieval practice", "Adaptive review scheduling", "Review outcomes", "When to interleave", "Generate a usable schedule", "Progress and plan adjustment", "Copyable progress record", "Final quality check"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, content)

    def test_study_plan_commands_are_operationally_registered(self):
        slash = (ROOT / "instructions" / "slash-command-execution.md").read_text(encoding="utf-8")
        for command in ("/study-plan", "/review-plan", "/retention"):
            with self.subTest(command=command):
                self.assertIn(command, slash)
        master = pelajar.MASTER.read_text(encoding="utf-8")
        self.assertIn("Intelligent Learning & Retention System", master)


    def test_cross_model_capability_standard_is_mandatory_and_adaptive(self):
        for profile in pelajar.PROFILES:
            with self.subTest(profile=profile):
                prompt = pelajar.read_prompt(profile)
                self.assertIn("# Mandatory module: Cross-Model Answer Quality", prompt)
                self.assertIn("Capability-aware execution", prompt)
                self.assertIn("Long inputs and context limits", prompt)
        content = (ROOT / "instructions" / "cross-model-answer-quality.md").read_text(encoding="utf-8")
        for phrase in ("task-specific capability envelope", "Bounded self-review", "Low-capability and tool-constrained fallback", "technically equivalent to a newer or paid model", "Observable answer-quality rubric"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, content)

    def test_cross_model_capability_evaluation_matrix_is_present_and_honest(self):
        matrix = (ROOT / "tests" / "cross-model-capability-validation.md").read_text(encoding="utf-8")
        for scenario in ("CM-01", "CM-03", "CM-06", "CM-10", "CM-18"):
            with self.subTest(scenario=scenario):
                self.assertIn(scenario, matrix)
        for phrase in ("Task fidelity", "Capability honesty", "Context discipline", "Within-model", "premium-model equivalence"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, matrix)

    def test_cross_model_manifest_release_metadata_is_synchronized(self):
        manifest = json.loads((ROOT / "AI-MODULES.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["version"], "4.0.0")
        module = next(item for item in manifest["modules"] if item["id"] == "cross-model-answer-quality")
        self.assertIn("capability-aware", module["description"])
        self.assertIn("context-limited and tool-constrained execution", module["triggers"])

    def test_universal_response_orchestration_is_mandatory_for_every_profile(self):
        for profile in pelajar.PROFILES:
            with self.subTest(profile=profile):
                prompt = pelajar.read_prompt(profile)
                self.assertIn("# Mandatory module: Universal Response Orchestration", prompt)
                self.assertIn("Intent-to-outcome compiler", prompt)
                self.assertIn("Capability negotiation", prompt)

    def test_orchestration_module_is_registered_and_preserves_learning_system(self):
        manifest = json.loads((ROOT / "AI-MODULES.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["version"], "4.0.0")
        module = next(item for item in manifest["modules"] if item["id"] == "universal-response-orchestration")
        self.assertEqual(module["path"], "instructions/universal-response-orchestration.md")
        content = (ROOT / "instructions" / "universal-response-orchestration.md").read_text(encoding="utf-8")
        for phrase in ("Intent-to-outcome compiler", "Select a response strategy by task shape", "Adaptive response architecture", "Dynamic effort and context allocation", "Interaction intelligence", "Capability negotiation", "Preservation of Pelajar's learning system", "exact five-stage lesson sequence"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, content)

    def test_core_profile_contains_universal_orchestration_without_optional_module_body(self):
        prompt = pelajar.read_prompt("core")
        self.assertIn("Universal Response Orchestration & Interaction Intelligence", prompt)
        self.assertNotIn("# Optional module: Universal-Response-Orchestration", prompt)


    def test_capability_bridge_is_mandatory_in_every_profile(self):
        for profile in pelajar.PROFILES:
            with self.subTest(profile=profile):
                prompt = pelajar.read_prompt(profile)
                self.assertIn("# Mandatory module: Legacy-Model Capability Bridge", prompt)
                self.assertIn("Stage 1 — PLAN", prompt)
                self.assertIn("Stage 2 — SOLVE", prompt)
                self.assertIn("Stage 3 — AUDIT", prompt)
                self.assertIn("Stage 4 — FINALIZE", prompt)

    def test_capability_bridge_manifest_and_release_metadata(self):
        manifest = json.loads((ROOT / "AI-MODULES.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["version"], "4.0.0")
        module = next(item for item in manifest["modules"] if item["id"] == "legacy-model-capability-bridge")
        self.assertEqual(module["path"], "instructions/legacy-model-capability-bridge.md")
        self.assertIn("stages", module["description"])
        self.assertTrue((ROOT / "tools" / "capability_bridge.py").is_file())

    def test_capability_bridge_stage_prompts_have_role_separation(self):
        task = "Calculate a percentage discount and explain it."
        plan = capability_bridge.build_stage_prompt("plan", task, "Price after discount is 80.")
        self.assertIn("STAGE 1 — PLAN", plan)
        self.assertIn("Numbered inventory", plan)
        solve = capability_bridge.build_stage_prompt("solve", task, "Price after discount is 80.", plan="1. Determine rate.")
        self.assertIn("STAGE 2 — SOLVE", solve)
        self.assertIn("PLAN ARTIFACT", solve)
        draft = "Original price is 100."
        audit = capability_bridge.build_stage_prompt("audit", task, "Price after discount is 80.", plan="1. Determine rate.", draft=draft)
        self.assertIn("STAGE 3 — AUDIT", audit)
        final = capability_bridge.build_stage_prompt("finalize", task, "Price after discount is 80.", plan="1. Determine rate.", draft=draft, audit="No arithmetic defect found.")
        self.assertIn("STAGE 4 — FINALIZE", final)
        self.assertIn("AUDIT ARTIFACT", final)

    def test_capability_bridge_rejects_missing_handoff_artifacts(self):
        with self.assertRaises(ValueError):
            capability_bridge.build_stage_prompt("solve", "Solve this")
        with self.assertRaises(ValueError):
            capability_bridge.build_stage_prompt("audit", "Solve this", plan="plan")
        with self.assertRaises(ValueError):
            capability_bridge.build_stage_prompt("finalize", "Solve this", plan="plan", draft="draft")

    def test_capability_bridge_cli_generates_a_real_stage_prompt(self):
        with tempfile.TemporaryDirectory() as directory:
            task_file = Path(directory) / "task.txt"
            output_file = Path(directory) / "plan-prompt.txt"
            task_file.write_text("Explain photosynthesis in three steps.", encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(ROOT / "tools" / "capability_bridge.py"),
                 "--stage", "plan", "--task-file", str(task_file),
                 "--output", str(output_file)],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue(output_file.is_file())
            self.assertIn("STAGE 1 — PLAN", output_file.read_text(encoding="utf-8"))
            self.assertIn("ORIGINAL USER TASK", output_file.read_text(encoding="utf-8"))

    def test_capability_bridge_cli_fails_when_required_handoff_is_missing(self):
        with tempfile.TemporaryDirectory() as directory:
            task_file = Path(directory) / "task.txt"
            task_file.write_text("Solve this problem.", encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(ROOT / "tools" / "capability_bridge.py"),
                 "--stage", "solve", "--task-file", str(task_file)],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(result.returncode, 2)
            self.assertIn("requires a non-empty plan artifact", result.stderr)

    def test_capability_bridge_manual_evaluation_matrix_exists(self):
        matrix = (ROOT / "tests" / "capability-bridge-validation.md").read_text(encoding="utf-8")
        for scenario in ("CB-01", "CB-04", "CB-11", "CB-16"):
            with self.subTest(scenario=scenario):
                self.assertIn(scenario, matrix)
        self.assertIn("single-pass baseline", matrix)
        self.assertIn("does not add model weights", matrix)

    def test_capability_bridge_rejects_empty_task_and_unknown_stage(self):
        with self.assertRaises(ValueError):
            capability_bridge.build_stage_prompt("plan", "  ")
        with self.assertRaises(ValueError):
            capability_bridge.build_stage_prompt("review", "Task")

    def test_homework_accuracy_engine_is_loaded_in_homework_profile(self):
        prompt = pelajar.read_prompt("homework")
        self.assertIn("# Optional module: Homework", prompt)
        for phrase in ("Evidence and factual-grounding protocol", "Evidence status", "Independent verification and contradiction check", "Correctness before confidence"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, prompt)

    def test_homework_accuracy_engine_is_not_forced_into_unrelated_profiles(self):
        for profile in ("core", "tutor", "practice", "methods"):
            with self.subTest(profile=profile):
                self.assertNotIn("# Optional module: Homework", pelajar.read_prompt(profile))

    def test_homework_manifest_and_release_metadata_are_synchronized(self):
        manifest = json.loads((ROOT / "AI-MODULES.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["version"], "4.0.0")
        module = next(item for item in manifest["modules"] if item["id"] == "homework")
        self.assertIn("independently check", module["description"])
        self.assertIn("source-grounded assignment responses", module["triggers"])

    def test_homework_accuracy_matrix_has_diverse_failure_scenarios(self):
        matrix = (ROOT / "tests" / "homework-accuracy-validation.md").read_text(encoding="utf-8")
        for scenario in ("HW-01", "HW-03", "HW-05", "HW-06", "HW-08", "HW-10", "HW-14"):
            with self.subTest(scenario=scenario):
                self.assertIn(scenario, matrix)
        for phrase in ("Evidence fidelity", "Quantitative integrity", "Uncertainty handling", "Compare baseline prompt"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, matrix)

    def test_homework_mode_preserves_command_words_and_academic_integrity(self):
        content = (ROOT / "instructions" / "homework-mode.md").read_text(encoding="utf-8")
        for phrase in ("State / name / list", "Calculate / solve", "Evaluate / justify / discuss", "Academic integrity", "Never fill an evidence gap", "Complete every answerable part"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, content)


class CompatibilityRuntimeTests(unittest.TestCase):
    def setUp(self):
        self.config = {"schema_version": "1.0", "runtime": {"name": "test-host"},
            "capabilities": {"multi_turn": True, "browsing": False, "file_access": True,
            "code_execution": False, "image_input": True, "audio_input": False,
            "structured_output": True, "max_input_chars": 1000}}

    def test_complex_task_uses_staged_workflow_when_supported(self):
        self.assertEqual(compatibility_runtime.resolve(self.config, {"complexity": "complex"})["stages"], ["PLAN", "SOLVE", "AUDIT", "FINALIZE"])

    def test_simple_task_stays_single_pass(self):
        self.assertEqual(compatibility_runtime.resolve(self.config, {"complexity": "simple"})["stages"], ["SINGLE_PASS"])

    def test_missing_capability_gets_honest_fallback(self):
        result = compatibility_runtime.resolve(self.config, {"requirements": ["code_execution"]})
        self.assertEqual(result["unsupported_requirements"], ["code_execution"])
        self.assertIn("do not claim it was run", result["fallbacks"][0]["action"])

    def test_no_multiturn_does_not_claim_staging(self):
        config = json.loads(json.dumps(self.config)); config["capabilities"]["multi_turn"] = False
        self.assertEqual(compatibility_runtime.resolve(config, {"complexity": "complex"})["stages"], ["SINGLE_PASS"])

    def test_input_limit_triggers_chunking(self):
        self.assertTrue(compatibility_runtime.resolve(self.config, {"input_chars": 1001})["chunking_required"])

    def test_unknown_input_limit_does_not_invent_chunk_size(self):
        config = json.loads(json.dumps(self.config)); del config["capabilities"]["max_input_chars"]
        self.assertFalse(compatibility_runtime.resolve(config, {"input_chars": 100000})["chunking_required"])

    def test_rejects_unknown_capability_key(self):
        config = json.loads(json.dumps(self.config)); config["capabilities"]["premium_model"] = True
        with self.assertRaises(ValueError): compatibility_runtime.validate_config(config)

    def test_rejects_non_boolean_capability(self):
        config = json.loads(json.dumps(self.config)); config["capabilities"]["browsing"] = "yes"
        with self.assertRaises(ValueError): compatibility_runtime.validate_config(config)

    def test_profile_packager_includes_runtime_module(self):
        for profile in pelajar.PROFILES:
            with self.subTest(profile=profile):
                self.assertIn("# Mandatory module: AI Compatibility Runtime", pelajar.read_prompt(profile))


class CooperativeIntelligenceTests(unittest.TestCase):
    def setUp(self):
        self.task = {"schema_version": "1.0", "task_id": "test-001", "task": "Explain a testable claim."}

    def test_prepare_generates_five_role_packets(self):
        import cooperative_intelligence as ci
        result = ci.prepare(self.task)
        self.assertEqual(len(result["assignments"]), 5)
        roles = [item["role"] for item in result["assignments"]]
        self.assertEqual(roles, ["solver_a", "solver_b", "verifier", "critic", "synthesizer"])
        self.assertIn("only the original task", result["assignments"][0]["independence_boundary"])

    def test_prepare_supports_minimum_role_selection(self):
        import cooperative_intelligence as ci
        result = ci.prepare({**self.task, "roles": ["solver_a", "verifier"]})
        self.assertEqual([item["role"] for item in result["assignments"]], ["solver_a", "verifier"])

    def test_prepare_rejects_missing_task_id(self):
        import cooperative_intelligence as ci
        with self.assertRaises(ValueError):
            ci.prepare({"schema_version": "1.0", "task": "Explain"})

    def test_reconcile_flags_support_and_refutation_as_contested(self):
        import cooperative_intelligence as ci
        bundle = {"schema_version": "1.0", "task_id": "t1", "responses": [
            {"response_id": "r1", "contributor_id": "a", "role": "solver_a",
             "claims": [{"claim_id": "c1", "text": "Claim X", "stance": "support", "evidence": []}]},
            {"response_id": "r2", "contributor_id": "b", "role": "solver_b",
             "claims": [{"claim_id": "c1", "text": "Claim X", "stance": "refute", "evidence": []}]}
        ]}
        self.assertEqual(ci.reconcile(bundle)["claims"][0]["status"], "contested")

    def test_agreement_without_sources_is_not_verification(self):
        import cooperative_intelligence as ci
        bundle = {"schema_version": "1.0", "task_id": "t1", "responses": [
            {"response_id": "r1", "contributor_id": "a", "role": "solver_a",
             "claims": [{"claim_id": "c1", "text": "Claim X", "stance": "support", "evidence": []}]},
            {"response_id": "r2", "contributor_id": "b", "role": "solver_b",
             "claims": [{"claim_id": "c1", "text": "Claim X", "stance": "support", "evidence": []}]}
        ]}
        self.assertEqual(ci.reconcile(bundle)["claims"][0]["status"], "agreement_unverified")

    def test_two_distinct_declared_sources_are_corroborated_not_proven(self):
        import cooperative_intelligence as ci
        bundle = {"schema_version": "1.0", "task_id": "t1", "responses": [
            {"response_id": "r1", "contributor_id": "a", "role": "solver_a",
             "claims": [{"claim_id": "c1", "text": "Claim X", "stance": "support",
              "evidence": [{"evidence_id": "e1", "source_id": "s1", "source_type": "primary", "description": "Source one"}]}]},
            {"response_id": "r2", "contributor_id": "b", "role": "solver_b",
             "claims": [{"claim_id": "c1", "text": "Claim X", "stance": "support",
              "evidence": [{"evidence_id": "e2", "source_id": "s2", "source_type": "secondary", "description": "Source two"}]}]}
        ]}
        result = ci.reconcile(bundle)
        self.assertEqual(result["claims"][0]["status"], "evidence_corroborated")
        self.assertIn("not that the claim is proven true", result["claims"][0]["evidence_limit"])

    def test_repeated_source_id_does_not_count_twice(self):
        import cooperative_intelligence as ci
        bundle = {"schema_version": "1.0", "task_id": "t1", "responses": [
            {"response_id": "r1", "contributor_id": "a", "role": "solver_a",
             "claims": [{"claim_id": "c1", "text": "Claim X", "stance": "support",
              "evidence": [{"evidence_id": "e1", "source_id": "same", "source_type": "primary", "description": "Same source"}]}]},
            {"response_id": "r2", "contributor_id": "b", "role": "solver_b",
             "claims": [{"claim_id": "c1", "text": "Claim X", "stance": "support",
              "evidence": [{"evidence_id": "e2", "source_id": "same", "source_type": "primary", "description": "Same source"}]}]}
        ]}
        self.assertEqual(ci.reconcile(bundle)["claims"][0]["status"], "provisionally_supported")

    def test_conflicting_text_variants_are_preserved(self):
        import cooperative_intelligence as ci
        bundle = {"schema_version": "1.0", "task_id": "t1", "responses": [
            {"response_id": "r1", "contributor_id": "a", "role": "solver_a",
             "claims": [{"claim_id": "c1", "text": "Claim X", "stance": "support", "evidence": []}]},
            {"response_id": "r2", "contributor_id": "b", "role": "solver_b",
             "claims": [{"claim_id": "c1", "text": "Claim Y", "stance": "support", "evidence": []}]}
        ]}
        result = ci.reconcile(bundle)["claims"][0]
        self.assertTrue(result["text_collision"])
        self.assertEqual(len(result["claim_text_variants"]), 2)
        self.assertEqual(result["status"], "contested")

    def test_rejects_duplicate_response_and_evidence_ids(self):
        import cooperative_intelligence as ci
        response = {"response_id": "r", "contributor_id": "a", "role": "solver",
          "claims": [{"claim_id": "c", "text": "X", "stance": "support",
          "evidence": [{"evidence_id": "e", "source_id": "s", "source_type": "primary", "description": "D"}]}]}
        with self.assertRaises(ValueError):
            ci.reconcile({"schema_version": "1.0", "task_id": "t", "responses": [response, response]})

    def test_rejects_invalid_evidence_type(self):
        import cooperative_intelligence as ci
        bundle = {"schema_version": "1.0", "task_id": "t", "responses": [
          {"response_id": "r", "contributor_id": "a", "role": "solver",
           "claims": [{"claim_id": "c", "text": "X", "stance": "support",
           "evidence": [{"evidence_id": "e", "source_id": "s", "source_type": "magic", "description": "D"}]}]}]}
        with self.assertRaises(ValueError):
            ci.reconcile(bundle)

    def test_cli_prepare_writes_assignments_json(self):
        with tempfile.TemporaryDirectory() as directory:
            task = Path(directory) / "task.json"
            output = Path(directory) / "assignments.json"
            task.write_text(json.dumps(self.task), encoding="utf-8")
            result = subprocess.run([sys.executable, str(ROOT / "tools" / "cooperative_intelligence.py"),
                "prepare", "--task-file", str(task), "--output", str(output)],
                capture_output=True, text=True, check=False)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(len(json.loads(output.read_text(encoding="utf-8"))["assignments"]), 5)

    def test_cli_reconcile_writes_claim_ledger(self):
        with tempfile.TemporaryDirectory() as directory:
            responses = Path(directory) / "responses.json"
            output = Path(directory) / "reconciled.json"
            data = {"schema_version": "1.0", "task_id": "t", "responses": [
                {"response_id": "r", "contributor_id": "a", "role": "solver",
                 "claims": [{"claim_id": "c", "text": "X", "stance": "support", "evidence": []}]}]}
            responses.write_text(json.dumps(data), encoding="utf-8")
            result = subprocess.run([sys.executable, str(ROOT / "tools" / "cooperative_intelligence.py"),
                "reconcile", "--responses-file", str(responses), "--output", str(output)],
                capture_output=True, text=True, check=False)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads(output.read_text(encoding="utf-8"))["claims"][0]["status"], "agreement_unverified")

    def test_empty_response_bundle_is_rejected(self):
        import cooperative_intelligence as ci
        with self.assertRaises(ValueError):
            ci.reconcile({"schema_version": "1.0", "task_id": "t", "responses": []})

    def test_profile_packager_includes_cooperative_module(self):
        for profile in pelajar.PROFILES:
            with self.subTest(profile=profile):
                self.assertIn("# Mandatory module: Cross-Model Cooperative Intelligence", pelajar.read_prompt(profile))

    def test_cooperative_manifest_and_release_metadata(self):
        manifest = json.loads((ROOT / "AI-MODULES.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["version"], "4.0.0")
        module = next(item for item in manifest["modules"] if item["id"] == "cross-model-cooperative-intelligence")
        self.assertEqual(module["path"], "instructions/cross-model-cooperative-intelligence.md")
        self.assertTrue((ROOT / "tools" / "cooperative_intelligence.py").is_file())

    def test_manual_validation_matrix_exists(self):
        matrix = (ROOT / "tests" / "cooperative-intelligence-validation.md").read_text(encoding="utf-8")
        for case in ("CCI-01", "CCI-09", "CCI-18", "CCI-20"):
            self.assertIn(case, matrix)


class AdaptiveIntelligenceTests(unittest.TestCase):
    def setUp(self):
        self.task = {"schema_version": "1.0", "task_id": "t1", "task_type": "research",
                     "required_capabilities": ["web"], "available_capabilities": ["web"],
                     "strategies": [{"id": "quick", "requires": [], "safe_default": True},
                                    {"id": "deep", "requires": ["web"], "safe_default": False},
                                    {"id": "code", "requires": ["python"], "safe_default": False}]}
        self.scores = {"correctness": 4, "completeness": 4, "evidence_quality": 4,
                       "constraint_adherence": 4, "uncertainty_calibration": 4}

    def record(self, strategy, status="verified", scores=None, task_type="research", suffix="x"):
        return {"schema_version": "1.0", "task_id": suffix, "task_type": task_type,
                "strategy_id": strategy, "status": status, "evaluator": "reviewer",
                "scores": scores or self.scores}

    def test_filters_strategies_by_declared_capabilities(self):
        result = adaptive_intelligence.recommend(self.task, [])
        self.assertEqual([x["strategy_id"] for x in result["estimates"]], ["quick", "deep"])

    def test_no_compatible_strategy_returns_blocked(self):
        task = dict(self.task, available_capabilities=[], strategies=[{"id": "web", "requires": ["web"]}])
        result = adaptive_intelligence.recommend(task, [])
        self.assertEqual(result["status"], "blocked")
        self.assertEqual(result["missing_capabilities"], ["web"])

    def test_missing_task_capability_blocks_even_if_a_fallback_candidate_exists(self):
        task = dict(self.task, required_capabilities=["web", "python"], available_capabilities=["web"])
        result = adaptive_intelligence.recommend(task, [])
        self.assertEqual(result["status"], "blocked")
        self.assertEqual(result["missing_capabilities"], ["python"])

    def test_high_risk_requires_more_verified_samples(self):
        task = dict(self.task, risk="high")
        history = [self.record("deep", suffix=str(i)) for i in range(3)]
        result = adaptive_intelligence.recommend(task, history, min_samples=3)
        self.assertEqual(result["status"], "cold_start")
        self.assertEqual(result["minimum_samples"], 6)

    def test_invalid_risk_is_rejected(self):
        task = dict(self.task, risk="extreme")
        with self.assertRaises(ValueError):
            adaptive_intelligence.validate_task(task)

    def test_cold_start_uses_safe_default(self):
        result = adaptive_intelligence.recommend(self.task, [])
        self.assertEqual(result["status"], "cold_start")
        self.assertEqual(result["recommendation"], "quick")

    def test_history_requires_minimum_verified_sample(self):
        history = [self.record("deep", suffix=str(i)) for i in range(2)]
        result = adaptive_intelligence.recommend(self.task, history, min_samples=3)
        self.assertEqual(result["status"], "cold_start")

    def test_verified_history_informs_selection(self):
        history = [self.record("deep", suffix=str(i)) for i in range(3)]
        result = adaptive_intelligence.recommend(self.task, history, min_samples=3)
        self.assertEqual(result["status"], "evidence_informed")
        self.assertEqual(result["recommendation"], "deep")

    def test_unverified_and_failed_records_are_excluded(self):
        history = [self.record("deep", status="unverified", suffix="a"),
                   self.record("deep", status="failed", suffix="b"),
                   self.record("deep", status="incomplete", suffix="c")]
        result = adaptive_intelligence.recommend(self.task, history, min_samples=1)
        self.assertEqual(result["status"], "cold_start")

    def test_wrong_task_type_does_not_influence_selection(self):
        history = [self.record("deep", task_type="writing", suffix=str(i)) for i in range(5)]
        result = adaptive_intelligence.recommend(self.task, history, min_samples=3)
        self.assertEqual(result["status"], "cold_start")

    def test_invalid_scores_rejected(self):
        bad = dict(self.record("quick"), scores=dict(self.scores, correctness=True))
        with self.assertRaises(ValueError):
            adaptive_intelligence.validate_result(bad)

    def test_duplicate_strategy_ids_rejected(self):
        task = dict(self.task, strategies=[{"id": "x", "requires": []}, {"id": "x", "requires": []}])
        with self.assertRaises(ValueError):
            adaptive_intelligence.validate_task(task)

    def test_history_report_counts_excluded_records(self):
        result = adaptive_intelligence.report([self.record("quick"), self.record("quick", status="failed", suffix="b")])
        self.assertEqual(result["groups"][0]["verified_sample_count"], 1)
        self.assertEqual(result["groups"][0]["excluded_record_count"], 1)

    def test_manifest_and_packager_include_adaptive_module(self):
        manifest = json.loads((ROOT / "AI-MODULES.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["version"], "4.0.0")
        module = next(item for item in manifest["modules"] if item["id"] == "adaptive-ai-intelligence-ecosystem")
        self.assertEqual(module["path"], "instructions/adaptive-ai-intelligence-ecosystem.md")
        self.assertIn("# Mandatory module: Adaptive AI Intelligence Ecosystem", pelajar.read_prompt("core"))

    def test_cli_recommend_and_record(self):
        with tempfile.TemporaryDirectory() as directory:
            task_file = Path(directory) / "task.json"
            result_file = Path(directory) / "result.json"
            history_file = Path(directory) / "history.json"
            task_file.write_text(json.dumps(self.task), encoding="utf-8")
            result_file.write_text(json.dumps(self.record("deep")), encoding="utf-8")
            rec = subprocess.run([sys.executable, str(ROOT / "tools" / "adaptive_intelligence.py"),
                "recommend", "--task-file", str(task_file), "--history-file", str(history_file)],
                capture_output=True, text=True, check=False)
            self.assertEqual(rec.returncode, 0, rec.stderr)
            self.assertEqual(json.loads(rec.stdout)["status"], "cold_start")
            add = subprocess.run([sys.executable, str(ROOT / "tools" / "adaptive_intelligence.py"),
                "record", "--result-file", str(result_file), "--history-file", str(history_file)],
                capture_output=True, text=True, check=False)
            self.assertEqual(add.returncode, 0, add.stderr)
            self.assertEqual(len(json.loads(history_file.read_text(encoding="utf-8"))["records"]), 1)

    def test_manual_validation_matrix_exists(self):
        matrix = (ROOT / "tests" / "adaptive-intelligence-validation.md").read_text(encoding="utf-8")
        for case in ("AIE-01", "AIE-06", "AIE-18", "AIE-20"):
            self.assertIn(case, matrix)



class AIDiscoverabilityTests(unittest.TestCase):
    def test_discovery_metadata_matches_canonical_manifest(self):
        manifest = json.loads((ROOT / "AI-MODULES.json").read_text(encoding="utf-8"))
        discovery = json.loads((ROOT / "ai-discovery.json").read_text(encoding="utf-8"))
        self.assertEqual(discovery["version"], manifest["version"])
        self.assertEqual(discovery["module_registry"]["count"], len(manifest["modules"]))
        self.assertEqual(len(discovery["module_registry"]["modules"]), len(manifest["modules"]))
        self.assertEqual(discovery["repository"], "https://github.com/Surabi-wq/Pelajar")
        self.assertEqual(discovery["canonical_source_policy"].startswith("The main branch"), True)
        for item in discovery["canonical_entrypoints"]:
            with self.subTest(entrypoint=item["path"]):
                self.assertTrue((ROOT / item["path"]).is_file())
                self.assertTrue(item["url"].startswith(discovery["repository"].replace("github.com", "raw.githubusercontent.com").replace("/Surabi-wq/Pelajar", "/Surabi-wq/Pelajar/main/")))
        for adapter in discovery["adapters"]:
            with self.subTest(adapter=adapter["platform"]):
                self.assertTrue((ROOT / adapter["path"]).is_file())
        for module in manifest["modules"]:
            with self.subTest(module=module["id"]):
                self.assertTrue((ROOT / module["path"]).is_file())
                self.assertIn(module["path"], [item["path"] for item in discovery["module_registry"]["modules"]])

    def test_llms_index_links_every_canonical_module(self):
        manifest = json.loads((ROOT / "AI-MODULES.json").read_text(encoding="utf-8"))
        index = (ROOT / "llms.txt").read_text(encoding="utf-8")
        self.assertIn(f"Version: {manifest['version']}", index)
        for module in manifest["modules"]:
            with self.subTest(module=module["id"]):
                self.assertIn(module["path"], index)

    def test_full_llms_bundle_is_exact_mirror(self):
        canonical = (ROOT / "AI-INSTRUCTIONS.md").read_text(encoding="utf-8")
        full_text = (ROOT / "llms-full.txt").read_text(encoding="utf-8")
        self.assertEqual(full_text, canonical)

    def test_software_catalogue_and_citation_metadata(self):
        manifest = json.loads((ROOT / "AI-MODULES.json").read_text(encoding="utf-8"))
        codemeta = json.loads((ROOT / "codemeta.json").read_text(encoding="utf-8"))
        citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
        self.assertEqual(codemeta["version"], manifest["version"])
        self.assertEqual(codemeta["codeRepository"], "https://github.com/Surabi-wq/Pelajar")
        self.assertIn("cff-version: 1.2.0", citation)
        self.assertIn(f'version: "{manifest["version"]}"', citation)

    def test_all_native_agent_adapters_delegate_to_canonical_entrypoint(self):
        paths = [
            "CLAUDE.md", "GEMINI.md", ".github/copilot-instructions.md",
            ".cursor/rules/pelajar.mdc", ".windsurf/rules/pelajar.md"
        ]
        for relative in paths:
            with self.subTest(path=relative):
                content = (ROOT / relative).read_text(encoding="utf-8")
                self.assertIn("AGENTS.md", content)

    def test_discovery_docs_are_in_package_validation(self):
        required = [
            "AGENTS.md", "llms.txt", "llms-full.txt", "ai-discovery.json",
            "codemeta.json", "CITATION.cff", "guides/ai-discovery-and-interoperability.md",
            ".cursor/rules/pelajar.mdc", ".windsurf/rules/pelajar.md"
        ]
        for relative in required:
            with self.subTest(path=relative):
                self.assertTrue((ROOT / relative).is_file())

    def test_versions_and_discovery_links_are_consistent(self):
        manifest = json.loads((ROOT / "AI-MODULES.json").read_text(encoding="utf-8"))
        version = manifest["version"]
        for relative in ["README.md", "AI-START-HERE.md", "AI-INSTRUCTIONS.md", "CHANGELOG.md"]:
            with self.subTest(path=relative):
                self.assertIn(version, (ROOT / relative).read_text(encoding="utf-8"))
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        self.assertNotIn("\\n- Apply", agents)
        self.assertIn("ai-discovery.json", agents)


if __name__ == "__main__":
    unittest.main()
