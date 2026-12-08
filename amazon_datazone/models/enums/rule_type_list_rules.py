from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleTypeListRules(str, Enum):
    METADATA_FORM_ENFORCEMENT = "METADATA_FORM_ENFORCEMENT"
    GLOSSARY_TERM_ENFORCEMENT = "GLOSSARY_TERM_ENFORCEMENT"

    __str__ = str.__str__


RuleTypeListRulesOrStr: TypeAlias = Annotated[RuleTypeListRules | str, open_enum_validator(RuleTypeListRules)]
