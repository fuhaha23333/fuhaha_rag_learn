import mimetypes
import os
import configparser

def loadtext(path):
    """
    读取指定路径的文本文件内容
    """
    path = path.strip()
    # 转换绝对路径
    filename = os.path.abspath(path)
    
    # 简单的文件检查
    if not os.path.isfile(filename):
        print(f"File {filename} not found")
        return None

    # 读取文档内容
    try:
        with open(filename, 'rb') as f:
            # 尝试 UTF-8 解码
            text = f.read().decode('utf-8')
            return text
    except Exception as e:
        print(f"Error reading file {filename}: {e}")
        return None

def getconfig():
    """
    读取根目录下的 config.ini
    """
    config = configparser.ConfigParser()
    # 假设我们在根目录运行 index.py 或 chat.py，所以直接读 config.ini
    config.read('config.ini')
    if "main" not in config:
        raise ValueError("config.ini 中缺少 [main] 配置项")
    return dict(config.items("main"))