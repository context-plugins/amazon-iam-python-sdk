from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsIdentityAndAccessManagementOperationsApi(str, Enum):
    """The data type of the parameter. Valid values are String, StringList, Number, NumberList, Arn, and ArnList."""

    STRING = "String"
    STRING_LIST = "StringList"
    NUMBER = "Number"
    NUMBER_LIST = "NumberList"
    ARN = "Arn"
    ARN_LIST = "ArnList"

    __str__ = str.__str__


TypeAwsIdentityAndAccessManagementOperationsApiOrStr: TypeAlias = Annotated[
    TypeAwsIdentityAndAccessManagementOperationsApi | str,
    open_enum_validator(TypeAwsIdentityAndAccessManagementOperationsApi),
]
