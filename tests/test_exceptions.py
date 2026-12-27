from __future__ import annotations

from contextlib import contextmanager
from typing import TYPE_CHECKING

import pytest

from location_ipfire_db_reader import IPAddressError, LocationIPFireDBReaderException, UnknownASNName

if TYPE_CHECKING:
    from collections.abc import Iterator


@contextmanager
def _context() -> Iterator[None]:
    yield


@pytest.mark.parametrize("exception", [IPAddressError("127.0.0.1"), UnknownASNName(1)])
def test_exception_leaves_a_context_manager_unchanged(exception: LocationIPFireDBReaderException) -> None:
    with pytest.raises(type(exception)) as caught, _context():
        raise exception

    assert caught.value is exception


def test_same_exceptions_are_equal_and_hashable() -> None:
    assert {IPAddressError("127.0.0.1")} == {IPAddressError("127.0.0.1")}
    assert {UnknownASNName(1)} == {UnknownASNName(1)}
