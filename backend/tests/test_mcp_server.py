import asyncio
from datetime import date

import psycopg
import pytest
from fastmcp import Client
from fastmcp.exceptions import ToolError

from paragraf import mcp_server
from paragraf.db import Chunk

LONG = Chunk("311/2001", date(2026, 12, 2), "paragraf-52", "§ 52", "Domácka práca", "x" * 2000)


def call(tool: str, **arguments):
    async def run():
        async with Client(mcp_server.mcp) as client:
            return await client.call_tool(tool, arguments)

    return asyncio.run(run())


class FakeConnection:
    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


def test_lists_the_corpus():
    laws = call("list_laws").structured_content["result"]

    labour_code = next(law for law in laws if law["number"] == "311/2001")
    assert labour_code["name"] == "Zákonník práce"
    assert labour_code["url"].endswith("/ZZ/2001/311/20261202.html")


def test_get_provision_accepts_section_forms(monkeypatch):
    asked = []

    def get_chunk(conn, law, anchor):
        asked.append((law, anchor))
        return LONG

    monkeypatch.setattr(mcp_server.db, "connect", FakeConnection)
    monkeypatch.setattr(mcp_server.db, "get_chunk", get_chunk)

    result = call("get_provision", law="311/2001", section="§ 52").structured_content

    assert asked == [("311/2001", "paragraf-52")]
    assert result["text"] == LONG.text and not result["truncated"]
    assert result["url"].endswith("/ZZ/2001/311/20261202.html#paragraf-52")


def test_get_provision_rejects_bad_sections(monkeypatch):
    monkeypatch.setattr(mcp_server.db, "connect", FakeConnection)
    monkeypatch.setattr(mcp_server.db, "get_chunk", lambda *args: None)

    with pytest.raises(ToolError, match="Not a § number"):
        call("get_provision", law="311/2001", section="ods. 1")
    with pytest.raises(ToolError, match="No § 999"):
        call("get_provision", law="311/2001", section="999")


def test_internal_errors_are_masked(monkeypatch):
    def down():
        raise psycopg.OperationalError('connection to "db" failed for user "paragraf"')

    monkeypatch.setattr(mcp_server.db, "connect", down)

    with pytest.raises(ToolError) as error:
        call("get_provision", law="311/2001", section="52")
    assert str(error.value) == "Error calling tool 'get_provision'"


def test_search_previews_long_provisions(monkeypatch):
    from paragraf.db import Hit

    monkeypatch.setattr(mcp_server, "embed", lambda texts: [None])
    monkeypatch.setattr(mcp_server.db, "connect", FakeConnection)
    monkeypatch.setattr(mcp_server.db, "vector_search", lambda conn, v, k: [Hit(LONG, 0.9)])

    [result] = call("search_law", query="práca z domu").structured_content["result"]

    assert result["truncated"]
    assert len(result["text"]) < len(LONG.text)


def test_search_refuses_long_queries(monkeypatch):
    monkeypatch.setattr(mcp_server, "embed", lambda texts: pytest.fail("embedded anyway"))

    with pytest.raises(ToolError, match="1000 characters"):
        call("search_law", query="x" * 1001)


@pytest.mark.parametrize("argument", ["law", "section"])
def test_get_provision_refuses_long_references(monkeypatch, argument):
    monkeypatch.setattr(mcp_server.db, "connect", lambda: pytest.fail("looked it up anyway"))

    arguments = {"law": "311/2001", "section": "52"} | {argument: " " * 21 + "x"}
    with pytest.raises(ToolError, match="20 characters"):
        call("get_provision", **arguments)
