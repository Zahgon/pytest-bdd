"""Cucumber json output formatter."""

from __future__ import annotations

import json
import math
import os
import time
from typing import TYPE_CHECKING, Literal, TypedDict

from typing_extensions import NotRequired

from .reporting import FeatureDict, ScenarioReportDict, StepReportDict, test_report_context_registry

if TYPE_CHECKING:
    from _pytest.config import Config
    from _pytest.config.argparsing import Parser
    from _pytest.reports import TestReport
    from _pytest.terminal import TerminalReporter


class ResultElementDict(TypedDict):
    status: Literal["passed", "failed", "skipped"]
    duration: int  # in nanoseconds
    error_message: NotRequired[str]


class TagElementDict(TypedDict):
    name: str
    line: int


class MatchElementDict(TypedDict):
    location: str


class StepElementDict(TypedDict):
    keyword: str
    name: str
    line: int
    match: MatchElementDict
    result: ResultElementDict


class ScenarioElementDict(TypedDict):
    keyword: str
    id: str
    name: str
    line: int
    description: str
    tags: list[TagElementDict]
    type: Literal["scenario"]
    steps: list[StepElementDict]


class FeatureElementDict(TypedDict):
    keyword: str
    uri: str
    name: str
    id: str
    line: int
    description: str
    language: str
    tags: list[TagElementDict]
    elements: list[ScenarioElementDict]


class FeaturesDict(TypedDict):
    features: dict[str, FeatureElementDict]


def add_options(parser: Parser) -> None:
    """Add pytest-bdd options."""
    pass


def configure(config: Config) -> None:
    pass


def unconfigure(config: Config) -> None:
    pass


class LogBDDCucumberJSON:
    """Logging plugin for cucumber like json output."""

    def __init__(self, logfile: str) -> None:
        logfile = os.path.expanduser(os.path.expandvars(logfile))
        self.logfile = os.path.normpath(os.path.abspath(logfile))
        self.features: dict[str, FeatureElementDict] = {}

    def _get_result(self, step: StepReportDict, report: TestReport, error_message: bool = False) -> ResultElementDict:
        """Get scenario test run result.

        :param step: `Step` step we get result for
        :param report: pytest `Report` object
        :return: `dict` in form {"status": "<passed|failed|skipped>", ["error_message": "<error_message>"]}
        """
        pass

    def _serialize_tags(self, item: FeatureDict | ScenarioReportDict) -> list[TagElementDict]:
        """Serialize item's tags.

        :param item: json-serialized `Scenario` or `Feature`.
        :return: `list` of `dict` in the form of:
            [
                {
                    "name": "<tag>",
                    "line": 2,
                }
            ]
        """
        pass

    def pytest_runtest_logreport(self, report: TestReport) -> None:
        pass

    def pytest_sessionstart(self) -> None:
        pass

    def pytest_sessionfinish(self) -> None:
        pass

    def pytest_terminal_summary(self, terminalreporter: TerminalReporter) -> None:
        pass
