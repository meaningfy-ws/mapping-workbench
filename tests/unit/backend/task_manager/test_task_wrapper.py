import pytest
from mongomock_motor import AsyncMongoMockClient

from mapping_workbench.backend.database.adapters.gridfs_storage import AsyncGridFSStorage
from mapping_workbench.backend.task_manager.services import task_wrapper


@pytest.mark.asyncio
async def test_init_task_binds_gridfs_storage_to_the_task_database(monkeypatch):
    """A background task runs on its own event loop; GridFS must use that loop's database,
    not the client cached by the API process (else: "Future attached to a different loop")."""
    task_database = AsyncMongoMockClient()["task_database"]
    previous_database = AsyncGridFSStorage.get_mongo_database()

    async def no_init_models(mongodb_database):
        pass

    monkeypatch.setattr(task_wrapper.DB, "get_loop_database", lambda: task_database)
    monkeypatch.setattr(task_wrapper, "init_project_models", no_init_models)
    try:
        await task_wrapper.init_task()
        assert AsyncGridFSStorage.get_mongo_database() is task_database
    finally:
        AsyncGridFSStorage.set_mongo_database(previous_database)
