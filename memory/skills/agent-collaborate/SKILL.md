---
name: agent-collaborate
description: '多 Agent 协作技能。用于：(1) 查看可用代理 (2) 发送消息给其他代理 (3) 分配任务给特定代理。使用 sessions_list 查看代理，sessions_send 发送消息。'
metadata:
  { "openclaw": { "emoji": "🤝" } }
---

# 多 Agent 协作 (Agent Collaborate)

## 可用代理

| 代理 ID | 用途 | 绑定频道 |
|--------|------|---------|
| `main` | 通用助手 | 飞书 (default 账号) |
| `claude-code` | 代码专家 | 飞书 (claude-code 账号) |

## 使用方式

### 1. 查看可用代理
```bash
# 列出所有活跃会话/代理
sessions_list
```

### 2. 发送消息给其他代理
```bash
# 发送消息给 claude-code 代理
sessions_send --agent-id claude-code --message "请帮我审查这段代码..."

# 发送消息给 main 代理
sessions_send --agent-id main --message "请帮我写一个文档..."
```

### 3. 任务分配模式

#### 模式 A: 代码任务 → Claude Code
当用户请求涉及：
- 代码编写/审查
- 架构设计
- Bug 调试
- 技术方案

使用：
```
sessions_send --agent-id claude-code --message "任务：{具体任务}"
```

#### 模式 B: 文档/通用任务 → Main
当用户请求涉及：
- 文档编写
- 问题解答
- 数据分析
- 日常助手

使用：
```
sessions_send --agent-id main --message "任务：{具体任务}"
```

### 4. 协作工作流

1. **接收任务**: 用户向任一代理发送请求
2. **评估任务**: 判断是否需要另一个代理的专业能力
3. **分配任务**: 使用 sessions_send 发送请求
4. **等待响应**: 获取另一个代理的回复
5. **整合回复**: 将结果返回给用户

## 示例

### 示例 1: 代码审查协作
```
用户 (向 main): 请帮我审查这段代码
main → sessions_send → claude-code: 请审查以下代码：[代码]
claude-code → 回复 → main: [审查意见]
main → 用户：这是代码审查结果...
```

### 示例 2: 技术文档协作
```
用户 (向 claude-code): 帮我写 API 文档并生成示例代码
claude-code → sessions_send → main: 请帮我编写 API 文档部分
main → 回复 → claude-code: [文档内容]
claude-code → 用户：[完整文档 + 代码]
```

## 注意事项
1. 保持消息简洁明了
2. 明确说明需要什么帮助
3. 等待响应后再继续
4. 避免循环依赖（A 等 B，B 等 A）
