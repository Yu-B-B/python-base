import faiss
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.docstore.in_memory import InMemoryDocstore
from langchain_community.vectorstores.utils import DistanceStrategy
from langchain_core.documents import Document


'''
1、在环境中安装faiss，pip install faiss-cpu

'''

model_name = "BAAI/bge-small-zh-v1.5"
model_kwargs = {'device': 'cuda'}  # 指定device可以有： cpu/cuda
encode_kwargs = {'normalize_embeddings': True}  # set True to compute cosine similarity

model = HuggingFaceEmbeddings(
    model_name=model_name,
    model_kwargs=model_kwargs,
    encode_kwargs=encode_kwargs,
)

# 拿到一个索引值,既然要计算索引，就需要加载出一个大模型，↑
size = model.embed_query("Hello world")
print(size)

length = len(model.embed_query("Hello world"))
print(length)

# 创建
index = faiss.IndexFlatL2(len(model.embed_query("Hello index")))

print(index)

# 创建FAISS对象
faiss_embedding = FAISS(
    embedding_function=model,  # 新版参数名是 embedding_function，传 Embeddings 对象
    index=index,
    docstore=InMemoryDocstore(),
    index_to_docstore_id={},
    relevance_score_fn=None,  # 可选：自定义相关性评分，None 用默认实现
    normalize_L2=False,  # 嵌入模型已 normalize，这里不用再归一化
    distance_strategy=DistanceStrategy.EUCLIDEAN_DISTANCE,  # 与 IndexFlatL2 保持一致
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
faiss_embedding.add_documents(docs, ids=ids)

results = faiss_embedding.similarity_search("什么是 FAISS？", k=4)
for doc in results:
    print(doc.metadata["source"], doc.page_content)


def load_model():
    print(model)


if __name__ == "__main__":
    load_model()
