from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Protocol(str, Enum):
    """The protocol in the physical endpoints of a connection."""

    ATHENA = "ATHENA"
    GLUE_INTERACTIVE_SESSION = "GLUE_INTERACTIVE_SESSION"
    HTTPS = "HTTPS"
    JDBC = "JDBC"
    LIVY = "LIVY"
    ODBC = "ODBC"
    PRISM = "PRISM"

    __str__ = str.__str__


ProtocolOrStr: TypeAlias = Annotated[Protocol | str, open_enum_validator(Protocol)]
