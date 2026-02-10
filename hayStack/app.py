import os, sys
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "common"))

from geo_gate import geo_only_or_refuse
from haystack import Pipeline, Document
from haystack.document_stores.in_memory import InMemoryDocumentStore
from haystack.components.embedders import SentenceTransformersTextEmbedder, SentenceTransformersDocumentEmbedder
from haystack.components.retrievers.in_memory import InMemoryEmbeddingRetriever

def build_pipeline():
    store = InMemoryDocumentStore()
    docs = [
        Document(content="Overpass QL queries OSM. Use around:radius(lat,lon) to search nearby POIs."),
        Document(content="Nominatim provides geocoding and reverse geocoding for OpenStreetMap."),
        Document(content="A bounding box (bbox) restricts map search to a rectangular area."),
        Document(content="PostGIS ST_DWithin finds geometries within distance; ST_Distance computes distance."),
        Document(content="OSRM is a routing engine to compute shortest paths and routes."),
        Document(content="Reverse geocoding converts coordinates (lat,lon) into a human-readable address."),
    ]
    MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

    doc_embedder = SentenceTransformersDocumentEmbedder(model=MODEL_NAME)
    doc_embedder.warm_up()
    docs = doc_embedder.run(documents=docs)["documents"]
    store.write_documents(docs)

    text_embedder = SentenceTransformersTextEmbedder(model=MODEL_NAME)
    retriever = InMemoryEmbeddingRetriever(document_store=store)

    pipe = Pipeline()
    pipe.add_component("text_embedder", text_embedder)
    pipe.add_component("retriever", retriever)
    pipe.connect("text_embedder.embedding", "retriever.query_embedding")
    return pipe

def run_query(query: str, k: int = 3):
    refusal = geo_only_or_refuse(query)
    if refusal:
        print(refusal)
        return

    pipe = build_pipeline()
    res = pipe.run({
        "text_embedder": {"text": query},
        "retriever": {"top_k": k},
    })

    docs = res["retriever"]["documents"]
    print("✅ Geomapping query accepted.\nResults:")
    for i, d in enumerate(docs, start=1):
        print(f"- ({i}) {d.content}")

if __name__ == "__main__":
    q = input("Enter search query: ").strip()
    run_query(q)
