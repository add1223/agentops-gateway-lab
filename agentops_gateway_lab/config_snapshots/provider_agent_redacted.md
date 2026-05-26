# Provider Agent配置 (脱敏)

## 配置片段
```yaml
provider:
  name: "***"
  endpoint: "https://***.example.com"
  api_key: "***REDACTED***"
  model: "gpt-4"

agent:
  max_retries: 3
  timeout: 30
```

## 说明
敏感信息已用***REDACTED***替换

---

# DeepSeek Provider 配置 (脱敏)

## 文件名: deepseek.yaml
## 位置: ~/.openclaw/providers/deepseek.yaml
## 用途: 定义 DeepSeek 模型服务提供商

## 配置片段
```yaml
name: deepseek
type: openai_compatible
base_url: https://api.deepseek.com/v1
api_key: ${DEEPSEEK_API_KEY}            # 从环境变量读取，已脱敏
models:
  - deepseek-chat
  - deepseek-coder
timeout: 120
retry: 2
```

## 说明
- API Key 通过环境变量 `DEEPSEEK_API_KEY` 注入，不在配置文件中明文存储
- 支持模型：deepseek-chat（对话模型）、deepseek-coder（代码模型）
- 超时时间：120秒
- 重试次数：2次
