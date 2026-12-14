# llm-proof-prune

LLM 辅助的程序化树搜索与节点剪枝算法实验仓库（面向结构化定理证明与树搜索求解问题）。

## 背景与定位

- **目标问题**：不是单纯靠对话 CoT 文字模拟推理的问答，而是适合**程序化树搜索**求解的问题（例如步骤较机械、分支庞大、可验证的定理证明或状态空间搜索）。
- **核心思路**：由程序维护搜索树与合法状态展开，在关键分支点调用本地/云端 LLM 评估节点价值、决定**跳过（剪枝）哪些低希望节点**，从而减少展开量、更快到达证明结果。

## 快速开始

### 1. 启动本地模型服务（示例：MiniCPM5-15B-A2.5B Q8）

```bash
llama-server \
  -m /Users/zuck/Documents/workspace/MiniCPM/models/MiniCPM5-15B-A2.5B-Q8_0.gguf \
  -a MiniCPM5-15B-A2.5B \
  --host 127.0.0.1 --port 8080 \
  -ngl 99 -fa on --min-p 0 -c 32768 --jinja
```

### 2. 安装依赖并跑最小连通性测试

```bash
uv sync
uv run python -m llm_proof_prune.client
```

可通过环境变量覆盖模型服务地址和名称：

```bash
export LLM_BASE_URL="http://127.0.0.1:8080/v1"
export LLM_MODEL="MiniCPM5-15B-A2.5B"
export LLM_API_KEY="local"
```
