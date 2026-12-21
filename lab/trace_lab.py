"""Small, offline examples for cases 04, 06, 08 and 11. No service clients."""

from collections import Counter
from dataclasses import dataclass
from typing import NamedTuple


@dataclass(frozen=True)
class Alert:
    source: str
    identifier: str
    device: str
    rule: str
    evidence: tuple[str, ...]
    urgency: int = 1


class CaseBook:
    """A single open review period. New urgency creates a separate review."""

    def __init__(self):
        self.attempts = Counter()
        self._received = {}
        self._open = {}
        self.cases = {}

    def receive(self, alert):
        key = (alert.source, alert.identifier)
        self.attempts[key] += 1
        if key in self._received:
            previous, case = self._received[key]
            if alert != previous:
                raise ValueError("An existing alert ID has different evidence")
            return case

        group = (alert.source, alert.device, alert.rule)
        current = self._open.get(group)
        if current is None or alert.urgency > current[0]:
            # Start at C-04 to match the worked example.
            case = f"C-{len(self.cases) + 4:02d}"
            self._open[group] = (alert.urgency, case)
            self.cases[case] = []
        else:
            case = current[1]
        self.cases[case].append(alert)
        self._received[key] = (alert, case)
        return case


def outcome(*, accepted, affected, failures, fresh_confirmation=None):
    """Evaluate a single-target receipt with independent post-action evidence."""
    if not accepted or affected != 1 or failures != 0:
        return "dispatch unverified"
    if fresh_confirmation is None:
        return "pending verification"
    if fresh_confirmation is True:
        return "verified"
    return "follow-up required"


class Score(NamedTuple):
    correct: int
    total: int
    missed: int
    escalations: int
    threats_closed: int


def score(truth, suggestions):
    labels = {"routine", "admin", "contained", "escalate"}
    if not truth or len(truth) != len(suggestions):
        raise ValueError("Expected one prediction per labeled example")
    if not (set(truth) | set(suggestions)) <= labels:
        raise ValueError("Unknown label")
    pairs = list(zip(truth, suggestions))
    return Score(
        correct=sum(t == p for t, p in pairs),
        total=len(pairs),
        missed=sum(t == "escalate" and p != "escalate" for t, p in pairs),
        escalations=truth.count("escalate"),
        threats_closed=sum(
            t in {"escalate", "contained"} and p in {"routine", "admin"}
            for t, p in pairs
        ),
    )


# All identifiers and classifications are fictional.
FIRST = Alert("lab", "A-17", "Alder", "review", ("E-1", "N-9"))
NEXT = Alert("lab", "A-18", "Alder", "review", ("E-2",))
RAISED = Alert("lab", "A-19", "Alder", "review", ("E-3",), urgency=2)
TRUTH = ("routine", "admin", "routine", "escalate", "contained", "escalate", "admin", "routine")
CAUTIOUS = ("routine", "admin", "routine", "escalate", "contained", "escalate", "admin", "escalate")
RISKY = ("routine", "admin", "routine", "routine", "contained", "escalate", "admin", "routine")


def main():
    book = CaseBook()
    for alert in (FIRST, FIRST, NEXT, RAISED):
        case = book.receive(alert)
        print(f"{alert.identifier} -> {case} | {len(book.cases[case])} unique alert(s) in case")
    for affected, observed in [(0, None), (1, None), (1, False), (1, True)]:
        state = outcome(accepted=True, affected=affected, failures=0, fresh_confirmation=observed)
        print(f"affected={affected}, confirmation={observed} -> {state}")
    for name, predictions in [("Cautious", CAUTIOUS), ("Risky", RISKY)]:
        result = score(TRUTH, predictions)
        print(f"{name}: {result.correct}/{result.total} correct, "
              f"{result.missed}/{result.escalations} missed, "
              f"{result.threats_closed} threats treated as routine")


if __name__ == "__main__":
    main()
