from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.summary_state import SummaryStateOrStr


class GetHumanReadableSummaryResponse(SdkBaseModel):
    summary_content: Optional[str] = Field(default=UNSET, alias="SummaryContent")
    """Summary content in the specified locale. Summary content is non-empty only if the SummaryState is AVAILABLE."""

    locale: Optional[str] = Field(default=UNSET, alias="Locale")
    """The locale that this response was generated for. This maps to the input locale."""

    summary_state: Optional[SummaryStateOrStr] = Field(default=UNSET, alias="SummaryState")
    """State of summary generation. This generation process is asynchronous and this attribute indicates the state of
    the generation process."""


class GetHumanReadableSummaryResponseDict(TypedDict):
    summary_content: NotRequired[str]
    locale: NotRequired[str]
    summary_state: NotRequired[SummaryStateOrStr]
