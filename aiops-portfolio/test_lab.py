import unittest
from lab import ApprovedRunbook, Event, IncidentLab, ServiceTwin, State


class IncidentTests(unittest.TestCase):
    def setUp(self):
        self.lab = IncidentLab(stability_window=3)

    def event(self, source, event_id, state, seq, now=0):
        return self.lab.ingest(Event(source, event_id, "demo-switch", state, seq), now)

    def test_correlates_multiple_sources(self):
        self.event("a", "1", State.DOWN, 1)
        self.event("b", "1", State.DOWN, 1)
        self.event("c", "1", State.DOWN, 1)
        self.assertEqual(len(self.lab.incidents), 1)
        self.assertEqual(len(self.lab.outbox), 1)

    def test_identical_source_event_is_idempotent(self):
        self.event("a", "1", State.DOWN, 1)
        self.assertEqual(self.event("a", "1", State.DOWN, 1), "duplicate")
        self.assertEqual(len(self.lab.outbox), 1)

    def test_recovery_waits_for_all_sources_and_stability(self):
        self.event("a", "1", State.DOWN, 1)
        self.event("b", "1", State.DOWN, 1)
        self.event("a", "2", State.UP, 2, 1)
        self.lab.tick(4)
        self.assertEqual(self.lab.status("demo-switch"), State.DOWN)
        self.event("b", "2", State.UP, 2, 4)
        self.lab.tick(6)
        self.assertEqual(len(self.lab.outbox), 1)
        self.lab.tick(7)
        self.assertEqual(self.lab.status("demo-switch"), State.UP)
        self.assertEqual(len(self.lab.outbox), 2)

    def test_new_down_cancels_recovery(self):
        self.event("a", "1", State.DOWN, 1)
        self.event("a", "2", State.UP, 2, 1)
        self.event("a", "3", State.DOWN, 3, 2)
        self.lab.tick(10)
        self.assertEqual(len(self.lab.outbox), 1)

    def test_stale_event_cannot_close_incident(self):
        self.event("a", "new", State.DOWN, 3)
        self.assertEqual(self.event("a", "old", State.UP, 2, 1), "stale")
        self.lab.tick(10)
        self.assertEqual(self.lab.status("demo-switch"), State.DOWN)

    def test_unknown_prevents_false_recovery(self):
        self.event("a", "1", State.DOWN, 1)
        self.event("a", "2", State.UP, 2, 1)
        self.event("b", "1", State.UNKNOWN, 1, 2)
        self.lab.tick(10)
        self.assertEqual(self.lab.status("demo-switch"), State.UNKNOWN)
        self.assertEqual(len(self.lab.outbox), 1)

    def test_reopening_creates_fresh_episode(self):
        self.event("a", "1", State.DOWN, 1)
        self.event("a", "2", State.UP, 2, 1)
        self.lab.tick(4)
        self.event("a", "3", State.DOWN, 3, 5)
        self.assertEqual(self.lab.incidents["demo-switch"].episode, 2)
        self.assertEqual(len(self.lab.outbox), 3)

    def test_unknown_is_not_down_or_up(self):
        self.assertEqual(self.lab.status("demo-switch"), State.UNKNOWN)
        self.event("a", "1", State.UNKNOWN, 1)
        self.assertEqual(self.lab.status("demo-switch"), State.UNKNOWN)
        self.assertEqual(len(self.lab.outbox), 0)

    def test_runbook_requires_approval_and_verifies(self):
        target = ServiceTwin()
        runbook = ApprovedRunbook(target)
        self.assertIn("approval required", runbook.recover(approved=False))
        self.assertFalse(target.running)
        self.assertEqual(runbook.recover(approved=True), "verified healthy")
        self.assertTrue(target.running)
        self.assertEqual(runbook.recover(approved=True), "already healthy")


if __name__ == "__main__":
    unittest.main(verbosity=2)
