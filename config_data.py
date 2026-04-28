md5_path = "./md5.txt"

collection_name = "knowledge_base"
persist_directory = "./chroma_db"

chunk_size = 1000
chunk_overlap = 100
separators = ["\n\n","\n",".","!","?"," ","，","。","！","？"]
max_split_count = 1000

similarity_threshold = 5

embedding_model = "text-embedding-v4"
chat_model = "qwen-plus"

session_config = {
    "configurable": {
        "session_id": "user_001",
    }
}