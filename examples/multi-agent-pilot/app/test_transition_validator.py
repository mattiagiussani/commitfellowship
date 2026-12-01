import unittest

from transition_validator import is_allowed


class TransitionValidatorTests(unittest.TestCase):
    def test_allows_main_workflow(self):
        workflow = ("READY", "IN_PROGRESS", "IMPLEMENTED", "REVIEW", "REVIEWED", "DONE")
        for current, target in zip(workflow, workflow[1:]):
            with self.subTest(current=current, target=target):
                self.assertTrue(is_allowed(current, target))

    def test_allows_protocol_branches(self):
        for current, target in (
            ("IN_PROGRESS", "WAITING_FEEDBACK"),
            ("IN_PROGRESS", "BLOCKED"),
            ("IN_PROGRESS", "PAUSED"),
            ("WAITING_FEEDBACK", "IN_PROGRESS"),
            ("WAITING_FEEDBACK", "REVIEW"),
            ("WAITING_FEEDBACK", "BLOCKED"),
            ("BLOCKED", "IN_PROGRESS"),
            ("BLOCKED", "READY"),
            ("BLOCKED", "WAITING_FEEDBACK"),
            ("REVIEW", "CHANGES_REQUESTED"),
            ("REVIEW", "WAITING_FEEDBACK"),
            ("REVIEW", "PAUSED"),
            ("CHANGES_REQUESTED", "IN_PROGRESS"),
            ("REVIEWED", "CHANGES_REQUESTED"),
        ):
            with self.subTest(current=current, target=target):
                self.assertTrue(is_allowed(current, target))

    def test_resumes_only_to_the_matching_pause_origin(self):
        for previous in ("IN_PROGRESS", "REVIEW"):
            for target in ("IN_PROGRESS", "REVIEW", "DONE"):
                with self.subTest(previous=previous, target=target):
                    self.assertEqual(
                        is_allowed("PAUSED", target, previous), target == previous
                    )

    def test_rejects_missing_or_invalid_pause_origin(self):
        self.assertFalse(is_allowed("PAUSED", "IN_PROGRESS"))
        for previous in ("READY", "PAUSED", "UNKNOWN", "review"):
            with self.subTest(previous=previous):
                self.assertFalse(is_allowed("PAUSED", "REVIEW", previous))
                self.assertFalse(is_allowed("PAUSED", previous, previous))

    def test_rejects_invalid_edges(self):
        for current, target in (
            ("UNKNOWN", "IN_PROGRESS"),
            ("READY", "UNKNOWN"),
            ("ready", "IN_PROGRESS"),
            ("READY", "in_progress"),
            ("READY", "READY"),
            ("READY", "IMPLEMENTED"),
            ("IN_PROGRESS", "REVIEW"),
            ("REVIEW", "DONE"),
            ("DONE", "READY"),
            ("DONE", "IN_PROGRESS"),
        ):
            with self.subTest(current=current, target=target):
                self.assertFalse(is_allowed(current, target))
