import unittest

from transition_validator import is_allowed


# Canonical uppercase state names from AGENT_PROTOCOL.md "States and transitions".
CANONICAL_STATES = (
    "READY",
    "IN_PROGRESS",
    "PAUSED",
    "WAITING_FEEDBACK",
    "BLOCKED",
    "IMPLEMENTED",
    "REVIEW",
    "CHANGES_REQUESTED",
    "REVIEWED",
    "DONE",
)

# Direct unconditional transition expectations, derived independently from the
# protocol table rather than from the implementation under test. PAUSED has no
# unconditional outgoing edge because resumption requires a matching `previous`
# state; DONE has no automatic outgoing edge because explicit reopening is
# outside this validator.
EXPECTED_DIRECT_TARGETS = {
    "READY": {"IN_PROGRESS"},
    "IN_PROGRESS": {"IMPLEMENTED", "WAITING_FEEDBACK", "BLOCKED", "PAUSED"},
    "WAITING_FEEDBACK": {"IN_PROGRESS", "REVIEW", "BLOCKED"},
    "BLOCKED": {"IN_PROGRESS", "READY", "WAITING_FEEDBACK"},
    "IMPLEMENTED": {"REVIEW"},
    "REVIEW": {"REVIEWED", "CHANGES_REQUESTED", "WAITING_FEEDBACK", "PAUSED"},
    "CHANGES_REQUESTED": {"IN_PROGRESS"},
    "REVIEWED": {"DONE", "CHANGES_REQUESTED"},
    "PAUSED": set(),
    "DONE": set(),
}

_PAUSE_ORIGINS = ("IN_PROGRESS", "REVIEW")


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

    def test_matches_protocol_table_for_every_state_pair(self):
        # Systematic check, including self-transitions and invalid shortcuts:
        # every ordered pair of canonical states must agree with the protocol
        # table when no previous state is supplied.
        for current in CANONICAL_STATES:
            expected = EXPECTED_DIRECT_TARGETS[current]
            for target in CANONICAL_STATES:
                with self.subTest(current=current, target=target):
                    if target in expected:
                        self.assertTrue(is_allowed(current, target))
                    else:
                        self.assertFalse(is_allowed(current, target))

    def test_paused_resumes_only_to_matching_valid_origin(self):
        # Every (previous, target) pair over all canonical states: the only
        # permitted resumption is target == previous in {IN_PROGRESS, REVIEW}.
        for previous in CANONICAL_STATES:
            for target in CANONICAL_STATES:
                with self.subTest(previous=previous, target=target):
                    expected = previous in _PAUSE_ORIGINS and target == previous
                    if expected:
                        self.assertTrue(is_allowed("PAUSED", target, previous))
                    else:
                        self.assertFalse(is_allowed("PAUSED", target, previous))
        for target in CANONICAL_STATES:
            with self.subTest(previous=None, target=target):
                self.assertFalse(is_allowed("PAUSED", target))

    def test_rejects_lowercase_and_unknown_names(self):
        # State names are case-sensitive; anything outside the canonical
        # uppercase names is rejected in any argument position.
        for state in CANONICAL_STATES:
            with self.subTest(state=state):
                self.assertFalse(is_allowed(state.lower(), "IN_PROGRESS"))
                self.assertFalse(is_allowed("READY", state.lower()))
        for current, target in (
            ("", "IN_PROGRESS"),
            ("READY", ""),
            ("UNKNOWN", "IN_PROGRESS"),
            ("READY", "UNKNOWN"),
            ("In_Progress", "IMPLEMENTED"),
            ("IN PROGRESS", "IMPLEMENTED"),
        ):
            with self.subTest(current=current, target=target):
                self.assertFalse(is_allowed(current, target))
        self.assertFalse(is_allowed("PAUSED", "in_progress", "IN_PROGRESS"))
        self.assertFalse(is_allowed("PAUSED", "IN_PROGRESS", "in_progress"))

    def test_previous_state_only_gates_paused(self):
        # `previous` is consulted only for PAUSED resumption: it must not open
        # any other rejected edge (in particular no automatic reopening of
        # DONE) and must not close an ordinary permitted edge.
        for current, target in (
            ("DONE", "IN_PROGRESS"),
            ("DONE", "READY"),
            ("REVIEW", "DONE"),
            ("READY", "IMPLEMENTED"),
            ("IMPLEMENTED", "IN_PROGRESS"),
        ):
            for previous in ("IN_PROGRESS", "REVIEW", "PAUSED", None):
                with self.subTest(current=current, target=target, previous=previous):
                    self.assertFalse(is_allowed(current, target, previous))
        for current, target in (
            ("READY", "IN_PROGRESS"),
            ("IN_PROGRESS", "PAUSED"),
            ("REVIEW", "REVIEWED"),
        ):
            with self.subTest(current=current, target=target, previous="PAUSED"):
                self.assertTrue(is_allowed(current, target, "PAUSED"))
