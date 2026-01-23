import os
from datetime import datetime

from cosmos import DbtDag, ProjectConfig, ProfileConfig, ExecutionConfig
from cosmos.profiles import SnowflakeUserPasswordProfileMapping

target_env = os.getenv("DBT_TARGET", "dev")
db_env = os.getenv("DBT_DATABASE", "dbt_db")
schema_env = os.getenv("DBT_SCHEMA", "dbt_schema")

profile_config = ProfileConfig(
    profile_name="dbt_src",
    target_name=target_env,
    profile_mapping=SnowflakeUserPasswordProfileMapping(
        conn_id="snowflake_conn", 
        profile_args={"database": db_env, "schema": schema_env},
    )
)

dbt_snowflake_dag = DbtDag(
    project_config=ProjectConfig("/usr/local/airflow/dbt",),
    operator_args={"install_deps": True},
    profile_config=profile_config,
    execution_config=ExecutionConfig(dbt_executable_path=f"{os.environ['AIRFLOW_HOME']}/dbt_venv/bin/dbt",),
    schedule="@daily",
    start_date=datetime(2026, 1, 23),
    catchup=False,
    dag_id="dbt_snowflake_dag",
)

dbt_snowflake_dag