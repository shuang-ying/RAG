import config_data as config
from langchain_chroma import Chroma


class VectorStoreService(object):
    def __init__(self, embedding):
        self.embedding = embedding

        self.vector_store = Chroma(
            collection_name=config.collection_name,
            embedding_function=self.embedding,
            persist_directory=config.persist_directory,
        )
    
    def get_retriever(self):
        retriever = self.vector_store.as_retriever(search_kwargs={"k": config.similarity_threshold})
        return retriever
    
if __name__ == "__main__":
    from langchain_community.embeddings import DashScopeEmbeddings
    embedding = DashScopeEmbeddings(model="text-embedding-v4")
    service = VectorStoreService(embedding)
    retriever = service.get_retriever()
    results = retriever.invoke("你好")
    print(results)
