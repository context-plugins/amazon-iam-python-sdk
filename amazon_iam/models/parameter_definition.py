from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_aws_identity_and_access_management_operations_api import (
    TypeAwsIdentityAndAccessManagementOperationsApiOrStr,
)


class ParameterDefinition(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the parameter."""

    type_: TypeAwsIdentityAndAccessManagementOperationsApiOrStr = Field(alias="Type")
    """The data type of the parameter. Valid values are String, StringList, Number, NumberList, Arn, and ArnList."""

    sub_type: Optional[str] = Field(default=UNSET, alias="SubType")
    """An optional subtype that further constrains the values that are allowed for the parameter."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the parameter."""

    is_required: Optional[bool] = Field(default=UNSET, alias="IsRequired")
    """Specifies whether you must supply a value for the parameter when you create a role from the template."""

    default_value: Optional[str] = Field(default=UNSET, alias="DefaultValue")
    """The value that the service uses for the parameter when you do not supply one."""

    immutable: Optional[bool] = Field(default=UNSET, alias="Immutable")
    """Specifies whether you can change the parameter value after you create the role."""


class ParameterDefinitionDict(TypedDict):
    name: str
    type_: TypeAwsIdentityAndAccessManagementOperationsApiOrStr
    sub_type: NotRequired[str]
    description: NotRequired[str]
    is_required: NotRequired[bool]
    default_value: NotRequired[str]
    immutable: NotRequired[bool]
