import os
import pytest
from airflow.models import DagBag

def test_dag_integrity():
    """
    Test that all DAGs in the dags folder can be loaded without errors.
    """
    dag_path = os.path.join(os.path.dirname(__file__), "../../dags")
    dagbag = DagBag(dag_folder=dag_path, include_examples=False)
    
    # Assert that there are no import errors
    assert len(dagbag.import_errors) == 0, f"DAG import errors: {dagbag.import_errors}"
    
    # Assert that we found some DAGs
    assert len(dagbag.dags) > 0, "No DAGs found in dags folder"
