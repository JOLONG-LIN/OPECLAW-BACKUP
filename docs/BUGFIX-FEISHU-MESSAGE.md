# 飞书机器人问题修复报告

## 问题诊断 (2026-03-11)

### 症状
- 用户反馈"龙门客栈"机器人收不到消息、不回复
- 用户 ID: `ou_f1985d90e810049ddb478927d0c1c1d5`

### 日志分析

| 时间 | 机器人 | 事件 | 状态 |
|------|--------|------|------|
| 16:56:21 | claude-code | dispatching | ❌ orphaned |
| 16:56:44 | default | dispatching | ❌ orphaned |
| 16:59:52 | default | dispatch complete | ✅ 成功 |
| 17:04:59 | claude-code | dispatching | ❌ orphaned |
| 17:07:40 | default | dispatch complete | ✅ 成功 (replies=2) |
| 17:09:01 | default | dispatch complete | ✅ 成功 (replies=1) |
| 17:10:31 | default | dispatching | ⏳ 处理中 |

### 根本原因

**claude-code 机器人持续失败**，而 default (main) 机器人工作正常。

可能原因：
1. **会话状态损坏** - claude-code agent 的会话可能处于错误状态
2. **模型 API 问题** - claude-code 使用的模型配置可能有问题
3. **工作空间问题** - claude-code 的 workspace 可能有损坏的缓存

### 已执行的修复

1. ✅ 添加消息恢复配置 (`messageRecovery`)
2. ✅ 添加心跳检测 (`heartbeat`)
3. ✅ 创建健康检查脚本 (`health-check.sh`)
4. ✅ 创建 watchdog 服务 (`com.openclaw.watchdog`)
5. ✅ 重启 gateway 应用新配置

### 需要用户操作

#### 1. 飞书开发者后台配置

登录飞书开发者后台，为两个应用配置长连接：

**应用 1 (cli_a93bbc1149629cbd - OpenClaw Assistant)**:
- 进入「事件与回调」→ 「订阅方式」
- 选择「使用长连接接收事件/回调」

**应用 2 (cli_a93bb3f1bff99bc8 - Claude Code/龙门客栈)**:
- 进入「事件与回调」→ 「订阅方式」
- 选择「使用长连接接收事件/回调」

#### 2. 权限申请

为 claude-code 应用申请以下权限之一：
- `contact:contact.base:readonly`
- `contact:contact:access_as_app`
- `contact:contact:readonly`
- `contact:contact:readonly_as_app`

申请链接：https://open.feishu.cn/app/cli_a93bb3f1bff99bc8/auth

### 监控和维护

#### 查看服务状态
```bash
~/.openclaw/scripts/manage.sh status
```

#### 查看健康检查日志
```bash
tail -20 /Users/jameslin/.openclaw/logs/watchdog.log
```

#### 手动重启网关
```bash
launchctl unload ~/Library/LaunchAgents/com.openclaw.daemon.plist
sleep 2
launchctl load ~/Library/LaunchAgents/com.openclaw.daemon.plist
```

### 自动恢复机制

已配置以下自动恢复功能：
1. **每分钟健康检查** - 检测 gateway 进程和消息处理状态
2. **卡住检测** - 如果多个消息处理卡住，自动重启 gateway
3. **日志监控** - 检测 orphaned message 和其他错误

---
修复时间：2026-03-11 17:10

## 模型配置优化 (2026-03-11 18:40)

### 优化内容

为两个机器人配置了不同的模型提供商，实现负载分散和冗余：

| 机器人 | Agent ID | 模型提供商 | 模型名称 | 上下文窗口 |
|--------|----------|-----------|---------|-----------|
| OpenClaw Assistant (default) | main | 阿里云 DashScope | Qwen 3.5 Plus | 256K |
| 龙门客栈/Claude Code | claude-code | Moonshot AI | Kimi K2 | 131K |

### 配置文件变更

```json
"env": {
  "ANTHROPIC_API_KEY": "sk-sp-...",
  "KIMI_API_KEY": "sk-sp-..."
},
"models": {
  "providers": {
    "anthropic": { "baseUrl": "https://coding.dashscope.aliyuncs.com/apps/anthropic", ... },
    "kimi": { "baseUrl": "https://api.moonshot.cn/v1", ... }
  }
},
"agents": {
  "list": [
    {"id": "main", "model": {"primary": "anthropic/qwen3.5-plus"}},
    {"id": "claude-code", "model": {"primary": "kimi/kimi-k2"}}
  ]
}
```

### 优势

1. **负载分散**: 两个机器人使用不同的 API 提供商，避免单点故障
2. **冗余备份**: 如果一个模型提供商出现问题，另一个仍可正常工作
3. **性能优化**: Kimi K2 在长文本处理上有优势，Qwen 3.5 Plus 在代码任务上表现良好
