from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeVariantVipskw(str, Enum):
    BUSINESS_DESCRIPTIONS = "BUSINESS_DESCRIPTIONS"
    BUSINESS_NAMES = "BUSINESS_NAMES"
    BUSINESS_GLOSSARY_ASSOCIATIONS = "BUSINESS_GLOSSARY_ASSOCIATIONS"

    __str__ = str.__str__


TypeVariantVipskwOrStr: TypeAlias = Annotated[TypeVariantVipskw | str, open_enum_validator(TypeVariantVipskw)]
