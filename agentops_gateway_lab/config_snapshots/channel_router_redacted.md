# Channel Router配置 (脱敏)

## 配置片段
```yaml
router:
  type: "channel_based"
  channels:
    - name: "***"
      id: "chan_***"
      enabled: true

  fallback:
    enabled: true
    default_channel: "***"

  rules:
    - pattern: "***"
      channel: "***"
```

## 说明
敏感信息已用***REDACTED***替换
