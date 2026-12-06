from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_with_type import ErrorWithType, ErrorWithTypeDict


class ErrorError(SdkBaseModel):
    """An error response from the Airtable API."""

    error: Optional[ErrorWithType] = UNSET


class ErrorErrorDict(TypedDict):
    error: NotRequired[ErrorWithTypeDict]
