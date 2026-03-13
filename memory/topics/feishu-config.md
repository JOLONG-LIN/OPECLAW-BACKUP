# 飞书机器人配置

## 机器人账号

### 1. OpenClaw Assistant (default)
- **APP ID**: `cli_a93bbc1149629cbd`
- **App Secret**: `8Kd7F5KDiW5ZYfqEZwO1SdnhBsxrNh2Y`
- **机器人 OpenID**: `ou_0bd67ba84b77ee2cc3b3bf7cfc47c008`
- **用途**: 通用助手

### 2. Claude Code (claude-code)
- **APP ID**: `cli_a93bb3f1bff99bc8`
- **App Secret**: `6Q1oXSJgbJifNkuUug5ZLg3Wasrf83hc`
- **机器人 OpenID**: `ou_5e494e79771cc9403961cf8db9fd7fe9`
- **用途**: Claude Code 代码助手

## 已批准用户
| 用户 ID | 批准时间 | 机器人 |
|---------|----------|--------|
| `ou_22c933ab683cd956b1aaebc4b0705266` | 2026-03-11 | default |
| `ou_f1985d90e810049ddb478927d0c1c1d5` | 2026-03-11 | default |

## 多 Agent 协作

两个机器人可以互相协作完成任务：

| 任务类型 | 负责代理 | 说明 |
|---------|---------|------|
| 通用任务 | `main` | 文档、问答、数据分析等 |
| 代码任务 | `claude-code` | 编程、审查、调试、架构设计 |

### 协作方式
1. 用户向任一机器人发送消息
2. 机器人评估是否需要另一个代理协助
3. 使用 `sessions_send` 工具请求协作
4. 整合结果后返回给用户

### 示例
- 向 **OpenClaw Assistant** 请求代码审查 → 自动转给 **Claude Code**
- 向 **Claude Code** 请求文档编写 → 自动转给 **OpenClaw Assistant**

## 连接模式
- **模式**: WebSocket
- **状态**: 两个账号均已启用

## 常用命令
```bash
# 查看配对请求
openclaw pairing list feishu

# 批准配对 (default 账号)
openclaw pairing approve feishu <CODE>

# 批准配对 (claude-code 账号)
openclaw pairing approve feishu:claude-code <CODE>

# 查看日志
openclaw logs --follow
```
