import os, sys
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "common"))

from geo_gate import geo_only_or_refuse
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.documents import Document

def build_geo_vectorstore():
    docs = [
        Document(page_content="Overpass QL queries OSM. Use around:radius(lat,lon) to search nearby POIs."),
        Document(page_content="Nominatim provides geocoding and reverse geocoding for OpenStreetMap."),
        Document(page_content="A bounding box (bbox) restricts map search to a rectangular area."),
        Document(page_content="PostGIS ST_DWithin finds geometries within distance; ST_Distance computes distance."),
        Document(page_content="OSRM is a routing engine to compute shortest paths and routes."),
        Document(page_content="Reverse geocoding converts coordinates (lat,lon) into a human-readable address."),
    ]
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    return FAISS.from_documents(docs, embeddings)

def run_query(query: str, k: int = 3):
    refusal = geo_only_or_refuse(query)
    if refusal:
        print(refusal)
        return

    vs = build_geo_vectorstore()
    hits = vs.similarity_search(query, k=k)

    print("✅ Geomapping query accepted.\nResults:")
    for i, d in enumerate(hits, start=1):
        print(f"- ({i}) {d.page_content}")

if __name__ == "__main__":
    q = input("Enter search query: ").strip()
    run_query(q)
