from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectionType(str, Enum):
    """The connection type of the Amazon Web Services Glue connection."""

    SNOWFLAKE = "SNOWFLAKE"
    BIGQUERY = "BIGQUERY"
    DOCUMENTDB = "DOCUMENTDB"
    DYNAMODB = "DYNAMODB"
    MYSQL = "MYSQL"
    OPENSEARCH = "OPENSEARCH"
    ORACLE = "ORACLE"
    POSTGRESQL = "POSTGRESQL"
    REDSHIFT = "REDSHIFT"
    SAPHANA = "SAPHANA"
    SQLSERVER = "SQLSERVER"
    TERADATA = "TERADATA"
    VERTICA = "VERTICA"
    ICEBERGRESTCATALOG = "ICEBERGRESTCATALOG"
    SNOWFLAKEICEBERGRESTCATALOG = "SNOWFLAKEICEBERGRESTCATALOG"
    DATABRICKSICEBERGRESTCATALOG = "DATABRICKSICEBERGRESTCATALOG"
    WORKDAYICEBERGRESTCATALOG = "WORKDAYICEBERGRESTCATALOG"
    WORKDAYLDQ = "WORKDAYLDQ"

    __str__ = str.__str__


ConnectionTypeOrStr: TypeAlias = Annotated[ConnectionType | str, open_enum_validator(ConnectionType)]
