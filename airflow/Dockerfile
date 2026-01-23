FROM astrocrpublic.azurecr.io/runtime:3.1-10
RUN python -m venv /usr/local/airflow/dbt_venv && \
    source /usr/local/airflow/dbt_venv/bin/activate && \
    /usr/local/airflow/dbt_venv/bin/pip install --no-cache-dir dbt-snowflake        