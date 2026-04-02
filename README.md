# # AI_RAG_Agent_robotvacuumcleaner — 智扫通机器人智能客服系统

基于 **RAG 检索增强生成 + Agent 智能体** 实现的扫地机器人专业智能客服系统，支持智能问答、故障排查、知识库检索、报告生成与流式交互，采用模块化工程化架构，可直接部署与二次扩展。

## 技术栈

- **Python 版本**：3.13

- **交互界面**：Streamlit 1.45.1

- **大模型框架**：LangChain、LangGraph

- **向量数据库**：Chroma 1.5.5

- **模型服务**：阿里通义千问（ChatTongyi + DashScopeEmbeddings）

- **配置管理**：YAML + python-dotenv

- **文件处理**：PDF/TXT/CSV 读取、向量切分与检索

## 环境准备

### 1. 安装依赖

```bash
# 激活虚拟环境后执行
pip install -r requirements.txt
```

### 2. 配置文件

进入 `config/` 目录完成配置：

- `rag.yml`：填写通义千问 API Key、配置模型名称

- `prompts.yml`：配置提示词文件路径

- `agent.yml` / `chroma.yml`：智能体与向量库参数

### 3. 知识库准备

将扫地机器人相关 PDF / TXT / CSV 文件放入：

```bash
data/external/
```

系统启动时会自动加载并构建向量索引。

## 快速启动

```bash
streamlit run app.py
```

启动成功后访问：`http://localhost:8501`

## 项目结构

```bash
AI_RAG_Agent/
├─ agent/                     # AI 智能体核心模块
│  ├─ tools/agent_tools.py    # 智能体工具集（RAG、报告生成等）
│  ├─ middleware.py           # 中间件（监控、日志、动态提示词）
│  └─ react_agent.py          # ReactAgent 决策与执行核心
├─ chroma_db/                 # Chroma 向量数据库存储目录
├─ config/                    # 项目配置文件
│  ├─ agent.yml
│  ├─ chroma.yml
│  ├─ prompts.yml
│  └─ rag.yml
├─ data/                      # 知识库数据目录
│  └─ external/               # 外部原始知识库
│       └─ records.csv
│     ├─ 扫地机器人100问.pdf
│     ├─ 扫拖一体机器人 100 问2.txt
│     ├─ 故障排除.txt
│     ├─ 维护保养.txt
│     └─ 选购指南.txt
├─ logs/                      # 运行日志自动生成目录
├─ model/                     # 模型工厂模块
│  └─ factory.py              # 聊天模型 & 向量模型实例化
├─ prompts/                   # 提示词文件
│  ├─ main_prompt.txt
│  ├─ rag_summarize.txt
│  └─ report_prompt.txt
├─ rag/                       # RAG 核心服务
│  ├─ rag_service.py          # 检索总结服务
│  └─ vector_store.py         # 文档加载 & 向量存储 & 检索
├─ utils/                     # 通用工具包
│  ├─ config_handler.py
│  ├─ file_handler.py
│  ├─ logger_handler.py
│  ├─ path_tool.py
│  └─ prompt_loader.py
├─ app.py                     # 项目启动入口（网页交互）
└─ requirements.txt           # 项目依赖清单
```

## 核心功能

1. **智能问答**
支持扫地机器人故障排查、使用咨询、选购建议、维护保养等专业问答。

2. **RAG 知识库检索**
自动加载本地 PDF/TXT/CSV 知识库，通过向量检索精准匹配答案，避免大模型幻觉。

3. **Agent 智能工具调用**
智能体自主决策是否调用检索工具，动态规划回答逻辑，支持多轮复杂对话。

4. **动态提示词切换**
普通对话 / 报告生成自动切换提示词，提升回答专业性与针对性。

5. **流式打字机输出**
网页端实现逐字流式回复，交互更流畅，支持历史对话记录保存。

6. **全链路日志监控**
工具调用、模型请求、异常报错统一日志记录，方便调试与问题排查。

## 注意事项

- 运行前必须在 `config/rag.yml` 中配置有效的通义千问 API Key。

- 首次启动会加载并构建向量库，文件较多时需等待片刻。

- 日志文件自动保存在 `logs/` 目录，程序异常可通过日志排查。

- 推荐 Python 3.13 运行环境，避免版本兼容问题。

## 项目亮点

- 完整工程化结构，模块职责清晰，适合学习与面试展示

- 融合 RAG + Agent 主流大模型应用技术栈

- 支持本地知识库私有化部署，数据安全可控

- 交互友好、部署简单，可快速迁移至其他行业客服场景
> （注：文档部分内容可能由 AI 生成）