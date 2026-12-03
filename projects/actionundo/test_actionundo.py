import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import actionundo

class ActionUndoTests(unittest.TestCase):
    def test_undo_returns_last_inverse(self):
        log = []
        actionundo.log_action(log, "click save", "click revert")
        actionundo.log_action(log, "type name", "clear name")
        self.assertEqual(actionundo.undo(log), "clear name")
        self.assertEqual(actionundo.undo(log), "click revert")

    def test_undo_empty_log_raises(self):
        with self.assertRaises(IndexError):
            actionundo.undo([])

    def test_missing_inverse_rejected(self):
        with self.assertRaises(ValueError):
            actionundo.log_action([], "click save", " ")

    def test_undo_removes_the_step(self):
        log = []
        actionundo.log_action(log, "click save", "click revert")
        actionundo.undo(log)
        self.assertEqual(log, [])

if __name__ == "__main__":
    unittest.main()
