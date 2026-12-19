import httpx
import numpy as np

from memwell.config import Settings
from memwell.embeddings import HashEmbedder, OpenAICompatibleEmbedder, make_embedder


def test_hash_embedder_is_deterministic_and_normalised():
    e = HashEmbedder(64)
    a = e.embed(["the cat sat on the mat", "the cat sat on the mat"])
    assert a.shape == (2, 64)
    assert np.allclose(a[0], a[1])
    assert abs(np.linalg.norm(a[0]) - 1.0) < 1e-5


def test_hash_embedder_similarity_tracks_word_overlap():
    e = HashEmbedder(256)
    q, near, far = e.embed(["coffee brewing tips", "tips for brewing coffee", "tax law in Spain"])
    assert float(q @ near) > float(q @ far)


def test_openai_compatible_embedder_uses_endpoint():
    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["path"] = request.url.path
        seen["auth"] = request.headers.get("authorization")
        body = request.read()
        import json

        inputs = json.loads(body)["input"]
        data = [{"index": i, "embedding": [float(i), 1.0, 0.0]} for i in range(len(inputs))]
        return httpx.Response(200, json={"data": data})

    e = OpenAICompatibleEmbedder(
        model="m",
        base_url="http://embed.test/v1",
        api_key="k",
        transport=httpx.MockTransport(handler),
    )
    out = e.embed(["a", "b"])
    assert out.shape == (2, 3)
    assert e.dimensions == 3
    assert seen == {"path": "/v1/embeddings", "auth": "Bearer k"}


def test_make_embedder_default_is_hash():
    assert make_embedder(Settings()).name == "hash-384"
