from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SearchScope(str, Enum):
    """The scope of the search."""

    ASSET = "ASSET"
    GLOSSARY = "GLOSSARY"
    GLOSSARY_TERM = "GLOSSARY_TERM"
    DATA_PRODUCT = "DATA_PRODUCT"

    __str__ = str.__str__


SearchScopeOrStr: TypeAlias = Annotated[SearchScope | str, open_enum_validator(SearchScope)]
