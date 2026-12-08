from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StsTag(SdkBaseModel):
    key: str = Field(alias="Key")
    """The key for a session tag. You can pass up to 50 session tags. The plain text session tag keys can’t exceed 128
    characters. For these and additional limits, see IAM and STS Character Limits in the IAM User Guide."""

    value: str = Field(alias="Value")
    """The value for a session tag. You can pass up to 50 session tags. The plain text session tag values can’t exceed
    256 characters. For these and additional limits, see IAM and STS Character Limits in the IAM User Guide."""


class StsTagDict(TypedDict):
    key: str
    value: str
