from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .credential_summary import CredentialSummary, CredentialSummaryDict
from .instance_property import InstanceProperty, InstancePropertyDict


class SubjectDetail(SdkBaseModel):
    subject_arn: Optional[str] = Field(default=UNSET, alias="subjectArn")
    """The ARN of the resource."""

    subject_id: Optional[str] = Field(default=UNSET, alias="subjectId")
    """The id of the resource"""

    enabled: Optional[bool] = UNSET
    """The enabled status of the subject."""

    x509_subject: Optional[str] = Field(default=UNSET, alias="x509Subject")
    """The x509 principal identifier of the authenticating certificate."""

    last_seen_at: Optional[str] = Field(default=UNSET, alias="lastSeenAt")
    """The ISO-8601 timestamp of the last time this subject requested temporary session credentials."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The ISO-8601 timestamp when the subject was created."""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """The ISO-8601 timestamp when the subject was last updated."""

    credentials: Optional[list[CredentialSummary]] = UNSET
    """The temporary session credentials vended at the last authenticating call with this subject."""

    instance_properties: Optional[list[InstanceProperty]] = Field(default=UNSET, alias="instanceProperties")
    """The specified instance properties associated with the request."""


class SubjectDetailDict(TypedDict):
    subject_arn: NotRequired[str]
    subject_id: NotRequired[str]
    enabled: NotRequired[bool]
    x509_subject: NotRequired[str]
    last_seen_at: NotRequired[str]
    created_at: NotRequired[str]
    updated_at: NotRequired[str]
    credentials: NotRequired[list[CredentialSummaryDict]]
    instance_properties: NotRequired[list[InstancePropertyDict]]
