from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeVariantXeozye(str, Enum):
    """The type of the metadata generation run."""

    BUSINESS_DESCRIPTIONS = "BUSINESS_DESCRIPTIONS"
    BUSINESS_NAMES = "BUSINESS_NAMES"
    BUSINESS_GLOSSARY_ASSOCIATIONS = "BUSINESS_GLOSSARY_ASSOCIATIONS"

    __str__ = str.__str__


TypeVariantXeozyeOrStr: TypeAlias = Annotated[TypeVariantXeozye | str, open_enum_validator(TypeVariantXeozye)]
