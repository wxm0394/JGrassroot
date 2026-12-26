"""Collector plugin interface. This repo holds the interface and mocks only;
real implementations stay local and mount via entry point / COLLECTOR_MODULE_PATH."""
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Iterator, Optional

@dataclass
class RawItem:
    source: str
    external_id: str
    fetched_at: str
    text_raw: str
    batch_id: str
    thread_id: Optional[str] = None
    parent_id: Optional[str] = None
    published_at: Optional[str] = None
    meta_json: dict = field(default_factory=dict)
    cohort_type: Optional[str] = None

class Collector(ABC):
    """Local collectors implement this interface. They only emit RawItems into
    raw_items and insert job rows: no LLM calls, no business logic."""
    source: str
    @abstractmethod
    def collect(self, batch_id: str) -> Iterator[RawItem]: ...
