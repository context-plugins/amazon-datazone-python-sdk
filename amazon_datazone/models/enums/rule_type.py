from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleType(str, Enum):
    """The type of the rule."""

    METADATA_FORM_ENFORCEMENT = "METADATA_FORM_ENFORCEMENT"
    GLOSSARY_TERM_ENFORCEMENT = "GLOSSARY_TERM_ENFORCEMENT"

    __str__ = str.__str__


RuleTypeOrStr: TypeAlias = Annotated[RuleType | str, open_enum_validator(RuleType)]
