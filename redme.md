## 📂 项目目录结构

```text
006_ragstudy/
├── 🗄️ chroma_db/           # [自动生成] 向量数据库持久化存储
├── 📂 data/                # [数据源] 存放 PDF/TXT 等原始语料
│   └── 📄 test.txt         # └── 测试用语料文件
├── 🐍 src/                 # [源码库] 核心功能模块封装
│   ├── 🐍 __init__.py      # ├── 包标识文件
│   ├── 🐍 load.py          # ├── 文档加载器 (Loader)
│   └── 🐍 splitter.py      # └── 文本分割器 (Splitter)
├── ⚙️ config.ini           # [配置] 项目全局环境与参数配置
├── 📝 docs.txt             # [清单] 待处理数据文件列表
├── 🚀 index.py             # [入口] 索引构建主程序 (Ingestion)
└── 💬 chat.py              # [入口] 对话交互主程序 (Chat Bot)