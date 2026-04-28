# from dotenv import load_dotenv
# load_dotenv()  # 加载环境变量


import config_data as config
import os
import hashlib
from datetime import datetime
from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter


def check_md5(md5_str: str):
    if not os.path.exists(config.md5_path):
        open(config.md5_path,"w",encoding="utf-8").close()
        return False
    else :
        for line in open(config.md5_path,"r",encoding="utf-8").readlines():
            if line.strip() == md5_str:
                return True
        return False
    

def save_md5(md5_str: str):
    with open(config.md5_path,"a",encoding="utf-8") as f:
        f.write(md5_str+"\n")
    

def get_string_md5(input_str: str,encoding="utf-8"):
    bytes_str = input_str.encode(encoding)
    md5 = hashlib.md5()
    md5.update(bytes_str)
    return md5.hexdigest()

       

class KnowledgeBaseService:

    def __init__(self):
        os.makedirs(config.persist_directory,exist_ok=True)

        self.chroma =Chroma(
            collection_name=config.collection_name,
            embedding_function=DashScopeEmbeddings(model="text-embedding-v4"),
            persist_directory=config.persist_directory,
        )
        self.spliter =RecursiveCharacterTextSplitter(
            chunk_size = config.chunk_size,
            chunk_overlap = config.chunk_overlap,
            separators=config.separators,
            length_function=len,
            
        )

    
    def upload_by_str(self,data,file_name):
        md5_hex = get_string_md5(data)
        if check_md5(md5_hex):
            return "[跳过] 文件已存在于知识库中，无需重复上传"
        
        if len(data) > config.max_split_count:
            knowledge_chunks = self.spliter.split_text(data)
        else:
            knowledge_chunks = [data]

        metadata = {
            "source": file_name,
            "create_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "operator": "system",
        }

        self.chroma.add_texts(
            knowledge_chunks,
            metadatas=[metadata for _ in knowledge_chunks],
        )

        save_md5(md5_hex)

        return "[成功] 文件上传向量库成功"

        

if __name__ == "__main__":
    service = KnowledgeBaseService()
    result = service.upload_by_str("这是一个测试文件","a.txt")
    print(result)