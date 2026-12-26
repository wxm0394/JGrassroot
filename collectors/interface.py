"""采集器插件接口（安全核心仓只放接口与 mock，真实实现留本地挂载）。"""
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
    """真实采集器在本地实现本接口，经 entry point 或 COLLECTOR_MODULE_PATH 挂载。
    只负责产出 RawItem 并写 raw_items + 插入 jobs，不调 LLM、不写业务逻辑。"""
    source: str
    @abstractmethod
    def collect(self, batch_id: str) -> Iterator[RawItem]: ...
