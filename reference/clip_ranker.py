"""Reconstructed reference: rank timestamped transcript segments, not a trained model."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Segment:
    start: float
    end: float
    text: str

def candidates(segments, limit=10, max_seconds=120):
    ranked = []
    for i, first in enumerate(segments):
        if first.start < 0:
            continue
        words = []
        for last in segments[i:]:
            duration = last.end - first.start
            if duration > max_seconds:
                break
            words.extend(last.text.split())
            if duration >= 30 and words:
                score = len(set(w.lower() for w in words)) / max(duration, 1)
                ranked.append((score, first.start, last.end, " ".join(words)))
    selected = []
    for item in sorted(ranked, reverse=True):
        if all(item[2] <= x[1] or item[1] >= x[2] for x in selected):
            selected.append(item)
        if len(selected) >= limit:
            break
    return selected

if __name__ == "__main__":
    print(candidates([Segment(0, 35, "Example transcript for local testing.")]))
