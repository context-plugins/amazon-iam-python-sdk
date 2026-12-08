from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.granularity import GranularityOrStr


class ActionGenerateServiceLastAccessedDetailsRequest(SdkBaseModel):
    action: Literal["GenerateServiceLastAccessedDetails"] = Field(
        default="GenerateServiceLastAccessedDetails", alias="Action"
    )
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    arn: str = Field(alias="Arn")
    """The ARN of the IAM resource (user, group, role, or managed policy) used to generate information about when the
    resource was last used in an attempt to access an Amazon Web Services service."""

    granularity: Optional[GranularityOrStr] = Field(default=UNSET, alias="Granularity")
    """The level of detail that you want to generate. You can specify whether you want to generate information about the
    last attempt to access services or actions. If you specify service-level granularity, this operation generates only
    service data. If you specify action-level granularity, it generates service and action data. If you don't include
    this optional parameter, the operation generates service data."""


class ActionGenerateServiceLastAccessedDetailsRequestDict(TypedDict):
    action: Literal["GenerateServiceLastAccessedDetails"]
    version: Literal["2010-05-08"]
    arn: str
    granularity: NotRequired[GranularityOrStr]
