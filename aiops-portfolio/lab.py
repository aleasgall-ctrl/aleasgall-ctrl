"""Standalone, synthetic incident and approval-gated recovery lab.

This is NEW portfolio example code, not a copy of any production system.
Python standard library only. No sockets, subprocesses, credentials or APIs.
"""
from dataclasses import dataclass, field
from enum import Enum


class State(str, Enum):
    UP = "UP"
    DOWN = "DOWN"
    UNKNOWN = "UNKNOWN"


@dataclass(frozen=True)
class Event:
    source: str
    event_id: str
    asset: str
    state: State
    sequence: int


@dataclass
class Incident:
    asset: str
    episode: int
    observations: dict[str, State] = field(default_factory=dict)
    recovery_since: int | None = None
    closed: bool = False


@dataclass(frozen=True)
class Notice:
    asset: str
    episode: int
    transition: str


class IncidentLab:
    """Deterministic in-memory lab; each asset can have one open incident."""

    def __init__(self, stability_window: int = 3):
        if stability_window <= 0:
            raise ValueError("stability_window must be positive")
        self.stability_window = stability_window
        self.now = 0
        self.seen: set[tuple[str, str]] = set()
        self.latest: dict[tuple[str, str], int] = {}
        self.observations: dict[str, dict[str, State]] = {}
        self.incidents: dict[str, Incident] = {}
        self.outbox: dict[tuple[str, int, str], Notice] = {}

    def _advance(self, now: int) -> None:
        if now < self.now:
            raise ValueError("lab clock cannot run backwards")
        self.now = now

    def _notice(self, incident: Incident, transition: str) -> None:
        key = (incident.asset, incident.episode, transition)
        self.outbox.setdefault(key, Notice(*key))

    def ingest(self, event: Event, now: int) -> str:
        self._advance(now)
        key = (event.source, event.event_id)
        if key in self.seen:
            return "duplicate"
        self.seen.add(key)
        source_key = (event.asset, event.source)
        if event.sequence <= self.latest.get(source_key, -1):
            return "stale"
        self.latest[source_key] = event.sequence
        observations = self.observations.setdefault(event.asset, {})
        observations[event.source] = event.state
        incident = self.incidents.get(event.asset)

        if event.state == State.DOWN and (incident is None or incident.closed):
            episode = 1 if incident is None else incident.episode + 1
            incident = Incident(event.asset, episode, observations.copy())
            self.incidents[event.asset] = incident
            self._notice(incident, "FIRING")
        if incident is not None and not incident.closed:
            incident.observations = observations.copy()
            if all(state == State.UP for state in observations.values()):
                if incident.recovery_since is None:
                    incident.recovery_since = now
            else:
                # A fresh DOWN or UNKNOWN invalidates recovery.
                incident.recovery_since = None
        return "accepted"

    def tick(self, now: int) -> None:
        self._advance(now)
        for incident in self.incidents.values():
            if (
                not incident.closed
                and incident.recovery_since is not None
                and now - incident.recovery_since >= self.stability_window
            ):
                incident.closed = True
                self._notice(incident, "RECOVERED")

    def status(self, asset: str) -> State:
        values = set(self.observations.get(asset, {}).values())
        if State.DOWN in values:
            return State.DOWN
        if not values or State.UNKNOWN in values:
            return State.UNKNOWN
        incident = self.incidents.get(asset)
        if incident and not incident.closed:
            return State.UNKNOWN  # checks up, incident not yet settled
        return State.UP


@dataclass
class ServiceTwin:
    """In-memory object representing a fictional service."""

    running: bool = False


@dataclass
class ApprovedRunbook:
    """Policy example: proposed action -> explicit approval -> verify.

    The only 'action' modifies a Python object. This does not call a model,
    contact any service, run a command, or implement real remote execution.
    """

    target: ServiceTwin

    def diagnose(self) -> str:
        return "healthy" if self.target.running else "service stopped: propose restart"

    def recover(self, *, approved: bool) -> str:
        if self.target.running:
            return "already healthy"
        if not approved:
            return "approval required; no change"
        self.target.running = True
        return "verified healthy" if self.target.running else "verification failed"


def main() -> None:
    lab = IncidentLab()
    asset = "demo-switch"
    print("SYNTHETIC INCIDENT LAB")
    for source in ("collector-a", "collector-b", "collector-c"):
        print(source, lab.ingest(Event(source, "1", asset, State.DOWN, 1), 0))
    print("firing notifications:", len(lab.outbox))
    print("duplicate:", lab.ingest(Event("collector-a", "1", asset, State.DOWN, 1), 1))
    for source in ("collector-a", "collector-b", "collector-c"):
        lab.ingest(Event(source, "2", asset, State.UP, 2), 2)
    print("before recovery settles:", lab.status(asset).value)
    lab.tick(5)
    print("after stability window:", lab.status(asset).value)
    print("notices:", [notice.transition for notice in lab.outbox.values()])
    print()
    print("SYNTHETIC AGENT RUNBOOK")
    runbook = ApprovedRunbook(ServiceTwin())
    print("diagnose:", runbook.diagnose())
    print("without approval:", runbook.recover(approved=False))
    print("with approval:", runbook.recover(approved=True))


if __name__ == "__main__":
    main()
