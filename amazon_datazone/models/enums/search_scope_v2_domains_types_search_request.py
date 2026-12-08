from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SearchScopeV2DomainsTypesSearchRequest(str, Enum):
    """Specifies the scope of the search for types."""

    ASSET_TYPE = "ASSET_TYPE"
    FORM_TYPE = "FORM_TYPE"
    LINEAGE_NODE_TYPE = "LINEAGE_NODE_TYPE"

    __str__ = str.__str__


SearchScopeV2DomainsTypesSearchRequestOrStr: TypeAlias = Annotated[
    SearchScopeV2DomainsTypesSearchRequest | str, open_enum_validator(SearchScopeV2DomainsTypesSearchRequest)
]
