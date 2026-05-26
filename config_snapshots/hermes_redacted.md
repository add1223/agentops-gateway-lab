# Hermes 配置文件（脱敏版）

## 文件位置

`~/.hermes/config.yaml`

## 完整配置示例

```yaml
# Hermes 全局配置

version: 1
data_dir: ~/.hermes/data

# Agent 定义
agents:
  - name: hermes-exp4-deepseek
    provider:
      type: openai_compatible
      base_url: https://api.deepseek.com/v1
      api_key: ${DEEPSEEK_API_KEY}
    model: deepseek-chat
    system_prompt: "你是 Hermes 网关上的代码专家。"
    temperature: 0.2
    max_tokens: 2048

  - name: hermes-exp4-qwen
    provider:
      type: ollama
      base_url: http://localhost:11434/v1
      api_key: local
    model: qwen3.6:27b
    system_prompt: "你是本地部署的 Hermes 助手。"
    temperature: 0.3
    max_tokens: 1024
    options:
      think: false
```

## 配置说明

### 全局配置

| 配置项 | 值 | 说明 |
|--------|-----|------|
| version | 1 | 配置版本 |
| data_dir | ~/.hermes/data | 数据目录 |

### Agent: hermes-exp4-deepseek

| 配置项 | 值 | 说明 |
|--------|-----|------|
| name | hermes-exp4-deepseek | Agent 名称 |
| provider.type | openai_compatible | 提供商类型 |
| provider.base_url | https://api.deepseek.com/v1 | API 端点 |
| provider.api_key | \${DEEPSEEK_API_KEY} | 环境变量引用 |
| model | deepseek-chat | 模型名称 |
| system_prompt | 代码专家提示 | 系统提示词 |
| temperature | 0.2 | 温度参数 |
| max_tokens | 2048 | 最大令牌数 |

### Agent: hermes-exp4-qwen

| 配置项 | 值 | 说明 |
|--------|-----|------|
| name | hermes-exp4-qwen | Agent 名称 |
| provider.type | ollama | 提供商类型 |
| provider.base_url | http://localhost:11434/v1 | 本地 Ollama 端点 |
| provider.api_key | local | 本地认证 |
| model | qwen3.6:27b | 模型名称 |
| system_prompt | 本地助手提示 | 系统提示词 |
| temperature | 0.3 | 温度参数 |
| max_tokens | 1024 | 最大令牌数 |
| options.think | false | 禁用思维链 |

## 敏感信息说明

以下配置项包含敏感信息，请使用环境变量：

- `${DEEPSEEK_API_KEY}` - DeepSeek API 密钥

建议在环境变量中设置：
```bash
export DEEPSEEK_API_KEY="sk-your-api-key"
```