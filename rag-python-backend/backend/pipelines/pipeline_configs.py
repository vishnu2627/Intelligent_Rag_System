#pipeline_runner.py
pipelines = [

    {
        "name": "SmallChunks-MiniLM-Vector",
        "chunk_size": 256,
        "embedding_model": "minilm",
        "retrieval": "vector"
    },

    {
        "name": "LargeChunks-MiniLM-Vector",
        "chunk_size": 700,
        "embedding_model": "minilm",
        "retrieval": "vector"
    },

    {
        "name": "MediumChunks-BGE-Vector",
        "chunk_size": 512,
        "embedding_model": "bge",
        "retrieval": "vector"
    },

    {
        "name": "MediumChunks-MiniLM-Hybrid",
        "chunk_size": 512,
        "embedding_model": "minilm",
        "retrieval": "hybrid"
    },

    {
        "name": "MultiQuery-MiniLM",
        "chunk_size": 512,
        "embedding_model": "minilm",
        "retrieval": "multi_query"
    },
    {
        "name":"MiniLM-ReRank",
        "chunk_size":512,
        "embedding_model":"minilm",
        "retrieval":"vector",
        "rerank":True
    },
    {
        "name":"Hybrid-Rerank",
        "chunk_size":512,
        "embedding_model":"bge",
        "retrieval":"hybrid",
        "rerank":True
    },
   {
    "name": "basic-vector",
    "chunk_size": 200,
    "embedding_model": "minilm",   # ✅ FIXED
    "retrieval": "vector",
    "rerank": False
},

{
    "name": "vector-rerank",
    "chunk_size": 200,
    "embedding_model": "minilm",   # ✅ FIXED
    "retrieval": "vector",
    "rerank": True
},

{
    "name": "multi-query",
    "chunk_size": 300,
    "embedding_model": "minilm",   # ✅ FIXED
    "retrieval": "multi_query",
    "rerank": True
},

{
    "name": "hybrid-search",
    "chunk_size": 400,
    "embedding_model": "minilm",   # ✅ FIXED
    "retrieval": "hybrid",
    "rerank": True
}
   
   
]