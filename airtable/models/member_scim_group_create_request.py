from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MemberScimGroupCreateRequest(SdkBaseModel):
    value: Optional[str] = UNSET
    """The ID of the member user."""


class MemberScimGroupCreateRequestDict(TypedDict):
    value: NotRequired[str]
