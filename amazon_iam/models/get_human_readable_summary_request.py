from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetHumanReadableSummaryRequest(SdkBaseModel):
    entity_arn: str = Field(alias="EntityArn")
    """Arn of the entity to be summarized. At this time, the only supported entity type is delegation-request"""

    locale: Optional[str] = Field(default=UNSET, alias="Locale")
    """A string representing the locale to use for the summary generation. The supported locale strings are based on the
    Supported languages of the Amazon Web Services Management Console ."""


class GetHumanReadableSummaryRequestDict(TypedDict):
    entity_arn: str
    locale: NotRequired[str]
