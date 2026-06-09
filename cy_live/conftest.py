# -*- coding: utf-8 -*-
"""pytest 픽스처 + 패키지 경로. 결정적: 제어 가능한 시계."""
import os
import sys

import pytest

sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from server.contexts.minihompy.diary import DiaryService          # noqa: E402
from server.contexts.minihompy.guestbook import GuestbookService  # noqa: E402
from server.contexts.minihompy.ilchon import IlchonService        # noqa: E402


@pytest.fixture
def clock():
    return {"t": 1_700_000_000.0}


@pytest.fixture
def diary(clock):
    return DiaryService(clock=lambda: clock["t"])


@pytest.fixture
def guestbook(clock):
    return GuestbookService(clock=lambda: clock["t"])


@pytest.fixture
def ilchon():
    return IlchonService()
