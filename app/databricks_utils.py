"""Utility functions for interacting with Databricks. This module is created by the Databricks integration and may be used, but cannot be modified by agent."""

import functools
import os
from collections.abc import Iterator
from contextlib import contextmanager
from typing import TYPE_CHECKING

import databricks.sql
import pandas as pd
import reflex as rx
from databricks.sdk import WorkspaceClient
from databricks.sdk.core import Config
from databricks.sdk.service.files import DirectoryEntry

if TYPE_CHECKING:
    from databricks.sql.client import Cursor
    from databricks.sql.parameters.native import TParameterCollection


databricks_cfg = Config()  # Pull environment variables for auth
databricks_http_path = f"/sql/1.0/warehouses/{databricks_cfg.warehouse_id}"


def credentials_provider():
    return databricks_cfg.authenticate


@contextmanager
def databricks_cursor() -> Iterator["Cursor"]:
    with (
        databricks.sql.connect(
            server_hostname=databricks_cfg.host,
            http_path=databricks_http_path,
            catalog=os.environ.get("DATABRICKS_CATALOG"),
            schema=os.environ.get("DATABRICKS_SCHEMA"),
            credentials_provider=credentials_provider,
        ) as connection,
        connection.cursor() as cursor,
    ):
        yield cursor


def sync_query_df(
    query: str,
    parameters: "TParameterCollection | None" = None,
) -> pd.DataFrame:
    """Run a select query and return the results as a DataFrame."""
    with databricks_cursor() as cursor:
        cursor.execute(query, parameters=parameters)
        return cursor.fetchall_arrow().to_pandas()  # pyright: ignore[reportUnknownVariableType]


async def async_query_df(
    query: str,
    parameters: "TParameterCollection | None" = None,
) -> pd.DataFrame:
    """Run a select query and return a coroutine/future for the results as a DataFrame."""
    return await rx.run_in_thread(functools.partial(sync_query_df, query, parameters))


def sync_execute(
    query: str,
    parameters: "TParameterCollection | None" = None,
) -> None:
    """Run a SQL query for side effects."""
    with databricks_cursor() as cursor:
        cursor.execute(query, parameters=parameters)


async def async_execute(
    query: str,
    parameters: "TParameterCollection | None" = None,
) -> None:
    """Run a SQL query for side effects (async)."""
    return await rx.run_in_thread(functools.partial(sync_execute, query, parameters))


def absolute_volume_path(relative_file_path: str) -> str:
    """Add the Volumes, catalog, and schema to the relative file path.

    Args:
        relative_file_path: The relative file path to the file in the current databricks schema.

    Returns:
        If the given path starts with /, it is directly returned, otherwise
        prefix Volumes, catalog, and schema to the given path.
    """
    if relative_file_path.startswith("/"):
        return relative_file_path

    volume_parts = ["Volumes"]
    if catalog := os.environ.get("DATABRICKS_CATALOG"):
        volume_parts.append(catalog)
    if schema := os.environ.get("DATABRICKS_SCHEMA"):
        volume_parts.append(schema)
    volume_parts.append(relative_file_path)

    return f"/{'/'.join(volume_parts)}"


def sync_list_directory_contents(dir_path: str) -> Iterator[DirectoryEntry]:
    w = WorkspaceClient(config=databricks_cfg)
    return w.files.list_directory_contents(
        absolute_volume_path(dir_path).rstrip("/") + "/"
    )


async def async_list_directory_contents(dir_path: str) -> Iterator[DirectoryEntry]:
    return await rx.run_in_thread(
        functools.partial(sync_list_directory_contents, dir_path)
    )


def sync_download_bytes(file_path: str) -> bytes:
    w = WorkspaceClient(config=databricks_cfg)
    contents = w.files.download(absolute_volume_path(file_path)).contents
    if contents is None:
        msg = f"File {file_path} does not exist or is empty."
        raise ValueError(msg)
    return contents.read()


async def async_download_bytes(file_path: str) -> bytes:
    return await rx.run_in_thread(functools.partial(sync_download_bytes, file_path))
