import re
from typing import List

def split_text_by_sentences(source_text: str, sentences_per_chunk: int, overlap: int) -> List[str]:
    """
    简单地把文档分割为多个知识块，每个知识块都包含指定数量的句子。
    支持 overlap (重叠) 以保持上下文连贯性。
    """
    if sentences_per_chunk < 2:
        raise ValueError("一个 chunk 至少要有2个句子！")
    
    # 简单地用中文标点分割句子
    sentences = re.split('(?<=[。！？])\s+', source_text)
    sentences = [sentence.strip() for sentence in sentences if sentence.strip() != '']

    if not sentences:
        return []

    chunks = []
    i = 0
    while i < len(sentences):
        # 确定当前块的结束位置
        end = min(i + sentences_per_chunk, len(sentences))
        
        # 拼接当前块的句子
        chunk_sentences = sentences[i:end]
        
        # 处理重叠 (Overlap): 如果不是第一块，往前多拿 overlap 个句子
        if overlap > 0 and i > 0:
            overlap_start = max(0, i - overlap)
            # 把前面的句子插到最前面
            prefix_sentences = sentences[overlap_start:i]
            chunk_sentences = prefix_sentences + chunk_sentences
            
        chunk = ' '.join(chunk_sentences)
        chunks.append(chunk.strip())
        
        # 移动窗口
        i += sentences_per_chunk

    return chunks