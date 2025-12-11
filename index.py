import ollama
import chromadb
import os

# --- 关键修改：从 src 包导入模块 ---
from src.load import loadtext, getconfig
from src.splitter import split_text_by_sentences

def main():
    print("🚀 开始构建索引...")
    
    # 1. 获取配置
    config = getconfig()
    embedmodel = config["embedmodel"]
    
    # 2. 初始化向量库
    # 这里使用 PersistentClient，数据会保存在当前目录下的 chroma_db 文件夹
    # 这样符合你的目录结构图
    chroma = chromadb.PersistentClient(path="./chroma_db")
    
    # 如果你想用服务器模式 (Client-Server)，请注释上面一行，改用下面这行：
    # chroma = chromadb.HttpClient(host="localhost", port=8000)

    # 重置集合 (方便测试，生产环境请慎用)
    try:
        chroma.delete_collection(name="ragdb")
    except:
        pass
        
    collection = chroma.get_or_create_collection(name="ragdb")

    # 3. 读取 docs.txt
    if not os.path.exists('docs.txt'):
        print("❌ 错误: docs.txt 不存在")
        return

    with open('docs.txt', 'r', encoding='utf-8') as f:
        file_paths = f.readlines()

    # 4. 遍历文件并处理
    for path in file_paths:
        path = path.strip()
        if not path: continue
        
        print(f"📄 处理文件: {path}")
        text = loadtext(path)
        
        if not text:
            continue

        # 切分文本 (8句话一块，重叠1句)
        chunks = split_text_by_sentences(text, sentences_per_chunk=8, overlap=1)
        
        if not chunks:
            print("   ⚠️  警告: 没有切分出任何内容")
            continue

        print(f"   ✂️  切分出 {len(chunks)} 个知识块，正在生成向量...")

        # 批量处理 (为了演示简单，这里还是逐个循环，生产环境可以批量传给 Ollama)
        for idx, chunk in enumerate(chunks):
            # 调用 Ollama 生成向量
            response = ollama.embeddings(model=embedmodel, prompt=chunk)
            embed = response['embedding']
            
            # 存入 Chroma
            collection.add(
                ids=[f"{path}_{idx}"],          # 唯一ID
                embeddings=[embed],             # 向量
                documents=[chunk],              # 原文
                metadatas=[{"source": path}]    # 元数据
            )
            print(".", end="", flush=True)
        print("\n")

    print("✅ 索引构建完成！数据已保存到 ./chroma_db")

if __name__ == "__main__":
    main()