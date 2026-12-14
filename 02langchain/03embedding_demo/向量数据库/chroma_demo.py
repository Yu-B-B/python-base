import sys
from pathlib import Path

from langchain_community.vectorstores.chroma import Chroma
from langchain_core.documents.base import Document

sys.path.append(str(Path(__file__).resolve().parent.parent))
from QwenCustomEmbedding import QwenCustomEmbedding

qwen_embedding = QwenCustomEmbedding('Qwen/Qwen3-Embedding-0.6B')

vector_store = Chroma(
    collection_name="t_news",
    embedding_function=qwen_embedding,
    persist_directory='../chroma_db'
)

# mock 10 条演示文档：page_content 是正文，metadata 放自定义标签
doc1 = Document(page_content="FAISS 是 Meta 开源的向量检索库，支持海量高维向量的近似最近邻搜索。", metadata={"source": "doc1", "category": "向量数据库"})
doc2 = Document(page_content="IndexFlatL2 使用欧氏距离做精确搜索，适合小规模数据验证。", metadata={"source": "doc2", "category": "索引类型"})
doc3 = Document(page_content="Embedding 模型把文本映射成高维向量，语义相近的文本在向量空间中距离更近。", metadata={"source": "doc3", "category": "嵌入基础"})
doc4 = Document(page_content="BGE 是智源开源的中文向量模型，bge-small-zh-v1.5 可以在本地 CPU 或 GPU 上运行。", metadata={"source": "doc4", "category": "嵌入模型"})
doc5 = Document(page_content="normalize_embeddings=True 会对向量做归一化，此时内积等价于余弦相似度。", metadata={"source": "doc5", "category": "相似度计算"})
doc6 = Document(page_content="LangChain 的 FAISS 向量库需要 embedding、index、docstore 和 id 映射四个核心组件。", metadata={"source": "doc6", "category": "LangChain"})
doc7 = Document(page_content="InMemoryDocstore 把文档放在内存中，适合演示，生产环境应换成持久化存储。", metadata={"source": "doc7", "category": "LangChain"})
doc8 = Document(page_content="similarity_search 返回和查询最相似的 k 个文档，k 一般取 3 到 5。", metadata={"source": "doc8", "category": "检索"})
doc9 = Document(page_content="metadata 可以存放来源、类别、时间等标签，检索时用来做过滤。", metadata={"source": "doc9", "category": "元数据"})
doc10 = Document(page_content="RAG 的基本流程是文档切分、向量化、相似度检索，最后把结果交给大模型生成答案。", metadata={"source": "doc10", "category": "RAG"})

docs = [doc1, doc2, doc3, doc4, doc5, doc6, doc7, doc8, doc9, doc10]

ids = ['id' + str(i + 1) for i in range(len(docs))]
vector_store.add_documents(docs, ids=ids)

results = vector_store.similarity_search("什么是 FAISS？", k=4)
for doc in results:
    print(doc.metadata["source"], doc.page_content)
