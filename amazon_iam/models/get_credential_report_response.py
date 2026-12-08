from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.report_format import ReportFormatOrStr


class GetCredentialReportResponse(SdkBaseModel):
    content: Optional[str] = Field(default=UNSET, alias="Content")
    """Contains the credential report. The report is Base64-encoded."""

    report_format: Optional[ReportFormatOrStr] = Field(default=UNSET, alias="ReportFormat")
    """The format (MIME type) of the credential report."""

    generated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="GeneratedTime")
    """The date and time when the credential report was created, in ISO 8601 date-time format."""


class GetCredentialReportResponseDict(TypedDict):
    content: NotRequired[str]
    report_format: NotRequired[ReportFormatOrStr]
    generated_time: NotRequired[RFC3339DateTime]
