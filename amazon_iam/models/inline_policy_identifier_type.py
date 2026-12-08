from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.attachment_type import AttachmentTypeOrStr


class InlinePolicyIdentifierType(SdkBaseModel):
    policy_name: str = Field(alias="PolicyName")
    """The name of the inline policy."""

    attachment_type: AttachmentTypeOrStr = Field(alias="AttachmentType")
    """The type of IAM entity that the inline policy is attached to."""

    attachment_name: str = Field(alias="AttachmentName")
    """The name of the IAM user, group, or role that the inline policy is attached to. Wildcard characters are supported
    to match multiple entities: use at most one * (matches any sequence of characters, including none), and any number
    of ? (each matches exactly one character)."""


class InlinePolicyIdentifierTypeDict(TypedDict):
    policy_name: str
    attachment_type: AttachmentTypeOrStr
    attachment_name: str
