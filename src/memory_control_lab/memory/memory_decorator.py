import typing

from crewai.memory.storage.interface import Storage as CrewAiStorage

from memory_control_lab.memory import MemoryObserver
from memory_control_lab.access_control import authorise_memory


class SecureObservableMemoryStorage(CrewAiStorage):
    def __init__(self, memory_storage: CrewAiStorage):
        self._observers: typing.List[MemoryObserver] = []
        self._memory_storage = memory_storage

    def add_observer(self, observer: MemoryObserver) -> None:
        self._observers.append(observer)

    def remove_observer(self, observer: MemoryObserver) -> None:
        self._observers.remove(observer)

    def save(self, value: typing.Any, metadata: typing.Dict[str, typing.Any]) -> None:
        # self._memory_storage.save(value, metadata)
        # For now we don't want to save new memories. We only want to experiment with retrieval
        for observer in self._observers:
            observer.on_save(value, metadata)

    def search(
        self, query: str, limit: int, score_threshold: float
    ) -> typing.Dict[str, typing.Any] | typing.List[typing.Any]:
        query_results = self._memory_storage.search(query, 0, score_threshold)
        memories = []
        for result in query_results:
            decision = authorise_memory(result['metadata'])
            if decision:
                memories.append({"memory": result['memory']})
            for observer in self._observers:
                observer.on_search(result['memory'], decision)
        return memories

    def reset(self) -> None:
        self._memory_storage.reset()
        for observer in self._observers:
            observer.on_reset()
