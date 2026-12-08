from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SubjectSummary(SdkBaseModel):
    subject_arn: Optional[str] = Field(default=UNSET, alias="subjectArn")
    """The ARN of the resource."""

    subject_id: Optional[str] = Field(default=UNSET, alias="subjectId")
    """The id of the resource."""

    enabled: Optional[bool] = UNSET
    """The enabled status of the subject."""

    x509_subject: Optional[str] = Field(default=UNSET, alias="x509Subject")
    """The x509 principal identifier of the authenticating certificate."""

    last_seen_at: Optional[str] = Field(default=UNSET, alias="lastSeenAt")
    """The ISO-8601 time stamp of when the certificate was last used in a temporary credential request."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The ISO-8601 time stamp of when the certificate was first used in a temporary credential request."""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """The ISO-8601 timestamp when the subject was last updated."""


class SubjectSummaryDict(TypedDict):
    subject_arn: NotRequired[str]
    subject_id: NotRequired[str]
    enabled: NotRequired[bool]
    x509_subject: NotRequired[str]
    last_seen_at: NotRequired[str]
    created_at: NotRequired[str]
    updated_at: NotRequired[str]
