# 多 Agent 协作配置

## 代理列表

| 代理 ID | 用途 | 绑定频道 | 系统提示 |
|--------|------|---------|---------|
| `main` | 通用助手 | 飞书 (default) | 你是 OpenClaw Assistant，一个通用的 AI 助手 |
| `claude-code` | 代码专家 | 飞书 (claude-code) | 你是 Claude Code，专业的代码助手 |

## 路由配置

```json
"bindings": [
  {
    "agentId": "main",
    "match": { "channel": "feishu", "accountId": "default" }
  },
  {
    "agentId": "claude-code",
    "match": { "channel": "feishu", "accountId": "claude-code" }
  }
]
```

## 会话工具

两个代理都可以使用以下工具进行通信：
- `sessions_list`: 查看其他活跃代理
- `sessions_send`: 发送消息给其他代理
- `sessions_history`: 获取其他代理的对话历史

## 工作流

1. 用户向任一飞书机器人发送消息
2. 消息根据账号路由到对应代理
3. 代理可以使用 sessions_send 请求另一个代理协助
4. 协作完成后返回结果给用户
