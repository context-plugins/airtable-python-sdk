from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RecordIdRequestReplaceRecord(SdkBaseModel):
    fields: dict[str, Any]
    """A mapping of field names (or field IDs when returnFieldsByFieldId is true) to their cell values. The structure
    depends on the field types defined in the table schema."""

    typecast: Optional[bool] = UNSET
    return_fields_by_field_id: Optional[bool] = Field(default=UNSET, alias="returnFieldsByFieldId")


class RecordIdRequestReplaceRecordDict(TypedDict):
    fields: dict[str, Any]
    typecast: NotRequired[bool]
    return_fields_by_field_id: NotRequired[bool]
