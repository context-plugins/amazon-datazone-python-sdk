from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeMetadataGenerationRunTypeStat(str, Enum):
    """The type of the metadata generation run type statistics."""

    BUSINESS_DESCRIPTIONS = "BUSINESS_DESCRIPTIONS"
    BUSINESS_NAMES = "BUSINESS_NAMES"
    BUSINESS_GLOSSARY_ASSOCIATIONS = "BUSINESS_GLOSSARY_ASSOCIATIONS"

    __str__ = str.__str__


TypeMetadataGenerationRunTypeStatOrStr: TypeAlias = Annotated[
    TypeMetadataGenerationRunTypeStat | str, open_enum_validator(TypeMetadataGenerationRunTypeStat)
]
