from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionGetHumanReadableSummaryRequest(SdkBaseModel):
    action: Literal["GetHumanReadableSummary"] = Field(default="GetHumanReadableSummary", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    entity_arn: str = Field(alias="EntityArn")
    """Arn of the entity to be summarized. At this time, the only supported entity type is delegation-request"""

    locale: Optional[str] = Field(default=UNSET, alias="Locale")
    """A string representing the locale to use for the summary generation. The supported locale strings are based on the
    Supported languages of the Amazon Web Services Management Console ."""


class ActionGetHumanReadableSummaryRequestDict(TypedDict):
    action: Literal["GetHumanReadableSummary"]
    version: Literal["2010-05-08"]
    entity_arn: str
    locale: NotRequired[str]
