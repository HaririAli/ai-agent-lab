import typing


class MemoryObserver(typing.Protocol):
    def on_save(self, memory: typing.Any, metadata: typing.Dict[str, typing.Any]) -> None:
        pass

    def on_search(self, memory: str, decision: bool) -> None:
        pass

    def on_reset(self) -> None:
        pass
