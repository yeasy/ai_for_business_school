"""Keep the decision rules in the chapters, figures, and worksheets consistent."""

from pathlib import Path
import re
import unittest
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]


class DecisionContracts(unittest.TestCase):
    def editions(self, path):
        for base, english in ((ROOT, False), (ROOT / "en", True)):
            yield (base / path).read_text(encoding="utf-8"), english

    def test_exit_review_excludes_sunk_costs_and_handles_zero_output(self):
        for path in ("09_landing/9.6_exit_discipline.md", "13_appendix/toolkit.md"):
            for text, en in self.editions(path):
                with self.subTest(path=path, english=en):
                    self.assertRegex(text, r"(?i)unrecoverable|cannot be recovered" if en
                                     else r"不可收回|无法收回|不能收回")
                    self.assertRegex(text, r"(?i)migration|switching" if en else "迁移|切换")
                    self.assertRegex(text, r"(?i)no accepted outcomes|zero accepted outcomes" if en
                                     else "零交付|合格结果为零")
                    self.assertNotRegex(text, r'\|"(Any stop signal|触发任一叫停信号)"\| S\(')

    def test_expansion_requires_results_and_no_stop_condition(self):
        for path in ("07_value/_images/budget_gates.svg", "10_strategy/10.5_pacing_reporting.md",
                     "13_appendix/toolkit.md"):
            for text, en in self.editions(path):
                if path.endswith(".svg"):
                    entries = [" ".join(node.text or "" for node in ET.fromstring(text).iter()
                                        if node.tag.endswith("text") and node.get("x") == "116")]
                elif path.endswith("toolkit.md"):
                    entries = [line for line in text.splitlines()
                               if re.search(r"pilot to expansion|试点.*扩展", line, re.I)
                               and ("9.6" in line or "10.5" in line)]
                    self.assertGreaterEqual(len(entries), 2)
                else:
                    entries = [next(line for line in text.splitlines() if "7.4_budget.md" in line)]
                for row in entries:
                    with self.subTest(path=path, english=en, row=row[:24]):
                        self.assertRegex(row, r"(?i)targets? met|met (?:its |the )?targets?" if en
                                         else "已达标|达到目标")
                        self.assertRegex(row, r"(?i)no stop|no reason to stop" if en else "无叫停|未触发叫停")

    def test_net_return_and_zero_output_are_defined_in_both_cost_sheets(self):
        for path in ("07_value/7.3_cost_benefit.md", "13_appendix/toolkit.md"):
            for text, en in self.editions(path):
                with self.subTest(path=path, english=en):
                    self.assertIn("benefits − costs" if en else "收益 − 成本", text)
                    self.assertNotRegex(text, r"systematically (?:overstates|inflates)|系统性虚高|系统性高估")
                    self.assertRegex(text, r"(?i)no accepted outcomes|zero accepted outcomes" if en
                                     else "零交付|合格结果为零")

    def test_return_and_deployment_have_different_denominators(self):
        for path in ("09_landing/9.1_why_fail.md", "13_appendix/evidence_index.md"):
            for text, en in self.editions(path):
                with self.subTest(path=path, english=en):
                    self.assertRegex(text, r"95% of organizations" if en else r"95% 的机构")
                    self.assertIn("integrated AI pilots" if en else "集成型 AI 试点", text)
        for text, _ in self.editions("09_landing/_images/pilot_pnl_split.svg"):
            self.assertNotRegex(text, r"四分之一|one in four|all organizations studied|全部受访机构")

    def test_technology_and_case_studies_do_not_generalize_from_aggregates(self):
        for text, _ in self.editions("01_essence/README.md"):
            self.assertNotRegex(text, r"只有第三级|Only the third can change")
        for path in ("08_cases/8.3_retail.md", "13_appendix/evidence_index.md",
                     "13_appendix/discussion.md"):
            for text, en in self.editions(path):
                with self.subTest(path=path, english=en):
                    self.assertIn("lower bounds" if en else "下限", text)
                    self.assertNotRegex(text, r"平均每家约 1.8 万元|每小时成交约 130 元|RMB 130 per hour")
        for text, en in self.editions("08_cases/8.5_klarna.md"):
            line = next(line for line in text.splitlines() if "4.44" in line)
            line = re.sub(r"\]\([^)]+\)", "]", line)
            groups = [float(value) for value in re.findall(r"\b(\d+(?:\.\d+)?)\b", line)]
            simple, a, complex_share, b, avg, c, d, revised = groups
            self.assertEqual(simple + complex_share, 100)
            self.assertAlmostEqual((simple * a + complex_share * b) / 100, avg)
            self.assertAlmostEqual((simple * c + complex_share * d) / 100, revised)
            self.assertEqual(avg, revised)
            self.assertLess(c, a)
