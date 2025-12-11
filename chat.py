import ollama
import chromadb
from src.load import getconfig

def main():
    # 1. 获取配置
    config = getconfig()
    embedmodel = config["embedmodel"]
    llmmodel = config["llmmodel"]

    print(f"🤖 初始化 RAG 系统 (LLM: {llmmodel})")

    # 2. 连接向量库
    # 必须指向和 index.py 相同的路径
    chroma = chromadb.PersistentClient(path="./chroma_db")
    
    # 如果是用服务器模式，改用下面这行:
    # chroma = chromadb.HttpClient(host="localhost", port=8000)

    try:
        collection = chroma.get_collection("ragdb")
    except Exception:
        print("❌ 错误: 还没有索引数据。请先运行 'python index.py'")
        return

    print("--------------------------------------------------")
    print("💬 系统就绪！请输入问题 (输入 quit 退出)")
    
    while True:
        query = input("\n👉 问题: ")
        if query.lower() == 'quit':
            break
        if not query.strip():
            continue

        print("🔍 正在检索...", end=" ")

        # A. 将问题转化为向量
        query_embed = ollama.embeddings(model=embedmodel, prompt=query)['embedding']

        # B. 在数据库中检索 (找最相似的3个片段)
        results = collection.query(
            query_embeddings=[query_embed],
            n_results=3
        )
        
        retrieved_docs = results['documents'][0]
        
        if not retrieved_docs:
            print("没有找到相关信息。")
            continue

        print(f"找到 {len(retrieved_docs)} 条相关背景。")
        
        # C. 拼接 Prompt
        context_str = "\n\n".join(retrieved_docs)
        
        prompt = f"""
        基于以下已知信息，简洁和专业地回答用户的问题。
        如果无法从已知信息中得到答案，请说"根据已知信息无法回答"。
        
        === 已知信息开始 ===
        {context_str}
        === 已知信息结束 ===
        
        用户问题: {query}
        """

        # D. 生成回答
        print("💡 回答:")
        stream = ollama.generate(model=llmmodel, prompt=prompt, stream=True)
        
        for chunk in stream:
            if "response" in chunk:
                print(chunk['response'], end='', flush=True)
        print("\n")

if __name__ == "__main__":
    main()