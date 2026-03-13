# OpenClaw 记忆备份与恢复系统

## 概述

为防止记忆文件意外丢失或被重置，已建立完整的备份和恢复机制。

---

## 备份机制

### 1. 定时自动备份（每小时）

**LaunchAgent**: `com.openclaw.backup`
- 路径：`/Users/jameslin/Library/LaunchAgents/com.openclaw.backup.plist`
- 频率：每 3600 秒（1 小时）
- 日志：`/Users/jameslin/.openclaw/logs/backup.log`

### 2. 重启前自动备份

在以下情况会自动备份记忆：
- **health-check.sh** 检测到 gateway 进程崩溃
- **watchdog.sh** 检测到消息处理卡住（>2 分钟）

### 3. 备份位置

```
/Users/jameslin/.openclaw/backups/
├── main/                    # 千机阁机器人备份
│   └── memory/
└── claude-code/            # 龙门客栈机器人备份
    └── memory/
```

### 4. 备份保留策略

- 自动清理超过 7 天的备份
- 保留最近一次的完整备份

---

## 恢复记忆

### 手动恢复

如果记忆文件丢失，执行：

```bash
# 从备份恢复记忆
/Users/jameslin/.openclaw/scripts/recover-memory.sh

# 然后重启 gateway
~/.openclaw/scripts/manage.sh restart
```

### 恢复内容

恢复脚本会恢复以下文件：
- `memory/` 目录下的所有记忆文件
- `MEMORY.md` - 记忆索引
- `SOUL.md`, `AGENTS.md`, `TOOLS.md` 等核心文件
- `RESPONSE.md` - 响应行为准则

---

## 脚本说明

| 脚本 | 用途 | 执行方式 |
|------|------|----------|
| `backup-memory.sh` | 手动或自动备份记忆 | 每小时自动执行 |
| `recover-memory.sh` | 从备份恢复记忆 | 需要时手动执行 |
| `health-check.sh` | 健康检查 + 崩溃恢复 | 每分钟自动执行 |
| `watchdog.sh` | 消息监控 + 超时恢复 | 持续运行 |

---

## 记忆文件位置

### 千机阁 (main agent)
```
/Users/jameslin/.openclaw/workspace/main/memory/
├── MEMORY.md           # 记忆索引
├── 2026-03-XX.md      # 每日记录
├── topics/             # 主题知识
├── projects/           # 项目上下文
└── daily/              # 日常日志
```

### 龙门客栈 (claude-code agent)
```
/Users/jameslin/.openclaw/workspace/claude-code/memory/
├── MEMORY.md           # 记忆索引
├── 2026-03-XX.md      # 每日记录
├── topics/             # 主题知识
├── projects/           # 项目上下文
└── daily/              # 日常日志
```

---

## 记忆丢失的可能原因

1. **watchdog 重启** - 当消息处理超时 (>2 分钟) 时自动重启
2. **health-check 重启** - 检测到 gateway 卡住时重启
3. **手动重启** - 使用 `manage.sh restart` 时
4. **会话过期** - session 文件被清理

## 预防措施

✅ **已实施：**
- 每小时自动备份
- 重启前自动备份
- 7 天备份保留策略
- 一键恢复脚本

✅ **用户操作建议：**
- 重要对话后手动备份：`/Users/jameslin/.openclaw/scripts/backup-memory.sh`
- 定期检查备份：`ls -la /Users/jameslin/.openclaw/backups/`
- 如需恢复：执行 `recover-memory.sh`

---

## 验证备份

```bash
# 查看备份文件
ls -la /Users/jameslin/.openclaw/backups/main/memory/
ls -la /Users/jameslin/.openclaw/backups/claude-code/memory/

# 查看备份日志
tail /Users/jameslin/.openclaw/logs/backup.log
```

---

*创建时间：2026-03-13*
*维护者：AI Assistant*
