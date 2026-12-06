from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .email_scim_user import EmailScimUser, EmailScimUserDict
from .name_scim_user import NameScimUser, NameScimUserDict
from .scim_meta import ScimMeta, ScimMetaDict


class ScimUser(SdkBaseModel):
    """A SCIM 2.0 User resource representing a provisioned user."""

    schemas: list[str]
    """The SCIM schema URIs for this resource."""

    id: str
    """The unique identifier for the SCIM user resource."""

    user_name: str = Field(alias="userName")
    """The unique username for the user, typically an email address."""

    name: Optional[NameScimUser] = UNSET
    """The user's name components."""

    emails: Optional[list[EmailScimUser]] = UNSET
    """The user's email addresses."""

    active: bool
    """Whether the user account is active."""

    title: Optional[str] = UNSET
    """The user's job title."""

    meta: Optional[ScimMeta] = UNSET
    """SCIM resource metadata."""


class ScimUserDict(TypedDict):
    schemas: list[str]
    id: str
    user_name: str
    name: NotRequired[NameScimUserDict]
    emails: NotRequired[list[EmailScimUserDict]]
    active: bool
    title: NotRequired[str]
    meta: NotRequired[ScimMetaDict]
