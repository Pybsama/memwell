import pytest

from memwell.embeddings import HashEmbedder
from memwell.store import Conflict, MemwellError, NotFound, Store


@pytest.fixture
def store(tmp_path):
    s = Store(tmp_path, HashEmbedder(128))
    yield s
    s.close()


def seed(collection):
    return collection.add(
        [
            {"text": "Alice prefers green tea in the morning", "metadata": {"user": "alice"}},
            {"text": "Bob drinks black coffee every day", "metadata": {"user": "bob"}},
            {
                "text": "Alice is allergic to peanuts",
                "metadata": {"user": "alice"},
                "document_id": "health",
            },
        ]
    )


def test_create_list_delete_collection(store):
    store.create("notes", "my notes")
    assert store.list() == ["notes"]
    assert store.get("notes").info()["description"] == "my notes"
    with pytest.raises(Conflict):
        store.create("notes")
    store.delete("notes")
    assert store.list() == []
    with pytest.raises(NotFound):
        store.get("notes")


def test_invalid_collection_name(store):
    with pytest.raises(MemwellError):
        store.create("../escape")


@pytest.mark.parametrize("mode", ["vector", "keyword", "hybrid"])
def test_search_modes_find_the_right_memory(store, mode):
    c = store.create("m")
    seed(c)
    results = c.search("what does alice drink? tea", k=2, mode=mode)
    assert results
    assert "tea" in results[0]["text"]


def test_filters(store):
    c = store.create("m")
    seed(c)
    results = c.search("drink", k=5, mode="vector", filters={"user": "bob"})
    assert [r["metadata"]["user"] for r in results] == ["bob"]
    results = c.search("alice", k=5, mode="keyword", filters={"document_id": "health"})
    assert len(results) == 1 and "peanuts" in results[0]["text"]
    with pytest.raises(MemwellError):
        c.search("x", filters={"bad key!": 1})


def test_delete_and_persistence(tmp_path):
    s = Store(tmp_path, HashEmbedder(128))
    c = s.create("m")
    added = seed(c)
    assert c.delete(filters={"document_id": "health"}) == 1
    assert c.delete(ids=[added[0].id]) == 1
    s.close()

    reopened = Store(tmp_path, HashEmbedder(128)).get("m")
    memories, total = reopened.list()
    assert total == 1
    assert memories[0].text.startswith("Bob")
    assert [r["text"] for r in reopened.search("coffee", mode="vector")][0].startswith("Bob")
    with pytest.raises(NotFound):
        reopened.get(added[0].id)


def test_update_metadata(store):
    c = store.create("m")
    m = seed(c)[0]
    assert c.update_metadata(m.id, {"pinned": True}).metadata == {"user": "alice", "pinned": True}
    assert c.update_metadata(m.id, {"x": 1}, replace=True).metadata == {"x": 1}


def test_chunking_on_add(store):
    c = store.create("m")
    long_text = " ".join(f"Fact {i} about the project." for i in range(300))
    memories = c.add([{"text": long_text, "document_id": "doc"}], chunk_size=300, chunk_overlap=30)
    assert len(memories) > 1
    assert {m.document_id for m in memories} == {"doc"}
    assert [m.chunk_index for m in memories] == list(range(len(memories)))


def test_embedder_mismatch_is_refused(tmp_path):
    Store(tmp_path, HashEmbedder(128)).create("m")
    with pytest.raises(Conflict):
        Store(tmp_path, HashEmbedder(64)).get("m")
