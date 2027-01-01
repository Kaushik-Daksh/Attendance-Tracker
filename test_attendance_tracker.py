import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from attendance_tracker import (
    PRESETS, apply_scenario, calculate_attendance, calculate_overall, main, read_target_percentage,
)


class ExitTests(unittest.TestCase):
    def test_interrupts_at_start_subject_entry_and_menu(self):
        custom = ["", str(len(PRESETS) + 1)]
        menu = custom + ["Math", "10", "8", "n"]
        for answers in ([], custom, menu, menu + ["1"]):
            for interruption in (KeyboardInterrupt, EOFError):
                with self.subTest(answers=answers, interruption=interruption):
                    output = io.StringIO()
                    with patch("builtins.input", side_effect=answers + [interruption]), redirect_stdout(output):
                        main()
                    self.assertIn("Goodbye!", output.getvalue())


class AttendanceTests(unittest.TestCase):
    def test_round_percentage_only_after_exact_division(self):
        record = calculate_attendance("Math", 160, 23)
        self.assertEqual(record["percentage"], 14.38)

    def test_target_input_rounds_decimal_ties_to_even(self):
        with patch("builtins.input", return_value="64.405%"):
            self.assertEqual(read_target_percentage(), 64.4)

    def test_invalid_targets_prompt_again(self):
        for raw in ("NaN", "Infinity", "-Infinity", "not a number", "%"):
            with self.subTest(raw=raw), patch("builtins.print") as message:
                with patch("builtins.input", side_effect=[raw, "80%"]):
                    self.assertEqual(read_target_percentage(), 80)
                message.assert_called_once()
                self.assertIn("valid number", message.call_args.args[0])

    def test_empty_target_keeps_current_default(self):
        with patch("builtins.input", return_value=""):
            self.assertEqual(read_target_percentage(82.5), 82.5)

    def test_recovery_ceiling_at_and_just_above_an_integer(self):
        # After two attended classes the ratio is 9/12, exactly 75%.
        for target, expected in ((75, 2), (75.01, 3)):
            with self.subTest(target=target):
                record = calculate_attendance("Math", 10, 7, target)
                self.assertEqual(record["required_classes"], expected)

    def test_exact_decimal_threshold_is_safe(self):
        record = calculate_attendance("Math", 250, 161, 64.4)
        self.assertEqual(record["status"], "SAFE")
        self.assertEqual(record["required_classes"], 0)
        self.assertEqual(record["safe_skips"], 0)

    def test_one_class_recovers_to_exact_target(self):
        record = calculate_attendance("English", 124, 78, 63.2)
        self.assertEqual(record["status"], "SHORTAGE ALERT")
        self.assertEqual(record["required_classes"], 1)
        recovered = apply_scenario(record, 2, 1, 63.2)
        self.assertEqual(recovered["status"], "SAFE")
        self.assertEqual(recovered["safe_skips"], 0)

    def test_one_safe_skip_lands_on_exact_target(self):
        record = calculate_attendance("History", 124, 79, 63.2)
        self.assertEqual(record["safe_skips"], 1)
        self.assertEqual(apply_scenario(record, 1, 1, 63.2)["status"], "SAFE")
        self.assertEqual(apply_scenario(record, 1, 2, 63.2)["status"], "SHORTAGE ALERT")

    def test_display_rounding_does_not_hide_shortage(self):
        record = calculate_attendance("Physics", 25000, 18749)
        self.assertEqual(record["percentage"], 75.0)
        self.assertEqual(record["status"], "SHORTAGE ALERT")
        self.assertEqual(record["required_classes"], 4)

    def test_overall_uses_each_subjects_recovery(self):
        records = [calculate_attendance("English", 124, 78, 63.2),
                   calculate_attendance("History", 124, 79, 63.2)]
        overall = calculate_overall(records, 63.2)
        self.assertEqual(overall["status"], "SHORTAGE ALERT")
        self.assertEqual(overall["required_classes"], 1)
        self.assertEqual(overall["safe_skips"], 0)

    def test_no_classes_conducted(self):
        record = calculate_attendance("History", 0, 0)
        self.assertEqual(record["status"], "NO DATA")
        self.assertEqual(record["percentage"], 0.0)


if __name__ == "__main__":
    unittest.main()
