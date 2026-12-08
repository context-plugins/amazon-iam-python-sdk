from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subject_summary import SubjectSummary, SubjectSummaryDict


class ListSubjectsResponse(SdkBaseModel):
    subjects: Optional[list[SubjectSummary]] = UNSET
    """A list of subjects."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token that indicates where the output should continue from, if a previous request did not show all results. To
    get the next results, make the request again with this value."""


class ListSubjectsResponseDict(TypedDict):
    subjects: NotRequired[list[SubjectSummaryDict]]
    next_token: NotRequired[str]
