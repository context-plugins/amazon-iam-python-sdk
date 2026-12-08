from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContextKeyType(str, Enum):
    """The data type of the value (or values) specified in the ContextKeyValues parameter."""

    STRING = "string"
    STRING_LIST = "stringList"
    NUMERIC = "numeric"
    NUMERIC_LIST = "numericList"
    BOOLEAN = "boolean"
    BOOLEAN_LIST = "booleanList"
    IP = "ip"
    IP_LIST = "ipList"
    BINARY = "binary"
    BINARY_LIST = "binaryList"
    DATE = "date"
    DATE_LIST = "dateList"

    __str__ = str.__str__


ContextKeyTypeOrStr: TypeAlias = Annotated[ContextKeyType | str, open_enum_validator(ContextKeyType)]
