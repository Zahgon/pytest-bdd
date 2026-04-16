from __future__ import annotations

import typing

from _pytest.terminal import TerminalReporter

from .reporting import test_report_context_registry

if typing.TYPE_CHECKING:
    from _pytest.config import Config
    from _pytest.config.argparsing import Parser
    from _pytest.reports import TestReport


def add_options(parser: Parser) -> None:
    pass


def configure(config: Config) -> None:
    pass


class GherkinTerminalReporter(TerminalReporter):  # type: ignore[misc]
    def __init__(self, config: Config) -> None:
        super().__init__(config)
        self.current_rule: str | None = None

    def pytest_runtest_logreport(self, report: TestReport) -> None:
        pass
