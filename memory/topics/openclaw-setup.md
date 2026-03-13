# OpenClaw 安装配置

## 安装信息
- **安装方式**: npm 全局安装
- **版本**: 2026.3.8
- **位置**: `~/.local/lib/node_modules/openclaw`

## Gateway 服务
- **状态**: LaunchAgent (运行中)
- **端口**: 18789
- **Dashboard**: http://127.0.0.1:18789/
- **日志**: `/tmp/openclaw/openclaw-YYYY-MM-DD.log`

## 配置文件
- **主配置**: `~/.openclaw/openclaw.json`
- **记忆目录**: `~/.openclaw/memory/`

## 常用命令
```bash
# Gateway 管理
openclaw gateway status
openclaw gateway restart
openclaw logs --follow

# Agent 交互
openclaw agent --session-id <id> --message "消息"

# 频道管理
openclaw channels status
openclaw pairing list feishu
```
