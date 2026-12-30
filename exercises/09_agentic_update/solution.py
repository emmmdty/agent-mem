# offline-ok
"""运行：python exercises/09_agentic_update/test_ex09.py
问题：核对“Agentic memory：写入时先问“这是新增还是修正””的标准库参考实现。
预计耗时：约 25 分钟。
"""

from dataclasses import dataclass, field


@dataclass
class Record:
    text: str
    tags: set[str] = field(default_factory=set)
    kind: str = "note"
    active: bool = True
    source_ids: list[int] = field(default_factory=list)


@dataclass
class Decision:
    action: str
    target: int | None


class AgenticJournal:
    def __init__(self) -> None:
        self.records: list[Record] = []
        self._reflected_sources: set[int] = set()

    def ingest(self, text: str, tags: set[str]) -> Decision:
        normalized = text.strip().casefold()
        for index, record in enumerate(self.records):
            if (
                record.kind == "note"
                and record.active
                and record.text.strip().casefold() == normalized
            ):
                return Decision("NOOP", index)
        for index, record in enumerate(self.records):
            if record.kind == "note" and record.active and record.tags & tags:
                record.active = False
                self.records.append(Record(text, set(tags), source_ids=[index]))
                return Decision("UPDATE", index)
        self.records.append(Record(text, set(tags)))
        return Decision("ADD", None)

    def reflect(self) -> Record | None:
        notes = [record for record in self.records if record.kind == "note" and record.active]
        if len(notes) < 2:
            return None
        counts: dict[str, int] = {}
        for note in notes:
            for tag in note.tags:
                counts[tag] = counts.get(tag, 0) + 1
        if not counts:
            return None
        tag, count = max(counts.items(), key=lambda item: item[1])
        sources = [self.records.index(note) for note in notes if tag in note.tags]
        if set(sources) <= self._reflected_sources:
            return None
        self._reflected_sources.update(sources)
        reflection = Record(
            text=f"近期有 {count} 条记录与“{tag}”有关",
            tags={"reflection", tag},
            kind="reflection",
            source_ids=sources,
        )
        self.records.append(reflection)
        return reflection
