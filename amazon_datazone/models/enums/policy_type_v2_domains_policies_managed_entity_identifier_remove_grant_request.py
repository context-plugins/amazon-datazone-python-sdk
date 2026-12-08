from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PolicyTypeV2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequest(str, Enum):
    """The type of the policy that you want to remove."""

    CREATE_DOMAIN_UNIT = "CREATE_DOMAIN_UNIT"
    OVERRIDE_DOMAIN_UNIT_OWNERS = "OVERRIDE_DOMAIN_UNIT_OWNERS"
    ADD_TO_PROJECT_MEMBER_POOL = "ADD_TO_PROJECT_MEMBER_POOL"
    OVERRIDE_PROJECT_OWNERS = "OVERRIDE_PROJECT_OWNERS"
    CREATE_GLOSSARY = "CREATE_GLOSSARY"
    CREATE_FORM_TYPE = "CREATE_FORM_TYPE"
    CREATE_ASSET_TYPE = "CREATE_ASSET_TYPE"
    CREATE_PROJECT = "CREATE_PROJECT"
    CREATE_ENVIRONMENT_PROFILE = "CREATE_ENVIRONMENT_PROFILE"
    DELEGATE_CREATE_ENVIRONMENT_PROFILE = "DELEGATE_CREATE_ENVIRONMENT_PROFILE"
    CREATE_ENVIRONMENT = "CREATE_ENVIRONMENT"
    CREATE_ENVIRONMENT_FROM_BLUEPRINT = "CREATE_ENVIRONMENT_FROM_BLUEPRINT"
    CREATE_PROJECT_FROM_PROJECT_PROFILE = "CREATE_PROJECT_FROM_PROJECT_PROFILE"
    USE_ASSET_TYPE = "USE_ASSET_TYPE"

    __str__ = str.__str__


PolicyTypeV2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequestOrStr: TypeAlias = Annotated[
    PolicyTypeV2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequest | str,
    open_enum_validator(PolicyTypeV2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequest),
]
