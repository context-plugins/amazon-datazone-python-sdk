from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectionTypeGlueConnection(str, Enum):
    """The type of the Amazon Web Services Glue connection."""

    ATHENA = "ATHENA"
    BIGQUERY = "BIGQUERY"
    DATABRICKS = "DATABRICKS"
    DOCUMENTDB = "DOCUMENTDB"
    DYNAMODB = "DYNAMODB"
    HYPERPOD = "HYPERPOD"
    IAM = "IAM"
    MYSQL = "MYSQL"
    OPENSEARCH = "OPENSEARCH"
    ORACLE = "ORACLE"
    POSTGRESQL = "POSTGRESQL"
    REDSHIFT = "REDSHIFT"
    S3 = "S3"
    SAPHANA = "SAPHANA"
    SNOWFLAKE = "SNOWFLAKE"
    SPARK = "SPARK"
    SQLSERVER = "SQLSERVER"
    TERADATA = "TERADATA"
    VERTICA = "VERTICA"
    WORKFLOWS_MWAA = "WORKFLOWS_MWAA"
    AMAZON_Q = "AMAZON_Q"
    MLFLOW = "MLFLOW"
    VPC = "VPC"
    GIT = "GIT"
    ICEBERGRESTCATALOG = "ICEBERGRESTCATALOG"
    SNOWFLAKEICEBERGRESTCATALOG = "SNOWFLAKEICEBERGRESTCATALOG"
    DATABRICKSICEBERGRESTCATALOG = "DATABRICKSICEBERGRESTCATALOG"
    WORKDAYICEBERGRESTCATALOG = "WORKDAYICEBERGRESTCATALOG"
    WORKDAYLDQ = "WORKDAYLDQ"

    __str__ = str.__str__


ConnectionTypeGlueConnectionOrStr: TypeAlias = Annotated[
    ConnectionTypeGlueConnection | str, open_enum_validator(ConnectionTypeGlueConnection)
]
