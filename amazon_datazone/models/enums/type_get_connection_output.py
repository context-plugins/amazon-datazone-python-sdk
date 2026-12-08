from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeGetConnectionOutput(str, Enum):
    """The type of the connection."""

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


TypeGetConnectionOutputOrStr: TypeAlias = Annotated[
    TypeGetConnectionOutput | str, open_enum_validator(TypeGetConnectionOutput)
]
