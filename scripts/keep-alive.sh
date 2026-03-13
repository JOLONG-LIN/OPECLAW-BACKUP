#!/bin/bash
# OpenClaw 后台运行脚本
# 保持系统在休眠时网络连接活跃

# 确保 OpenClaw Gateway 运行
if ! pgrep -f "openclaw.*gateway" > /dev/null; then
    echo "[$(date)] Starting OpenClaw Gateway..." >> /Users/jameslin/.openclaw/logs/openclaw.log
    /Users/jameslin/.local/bin/openclaw gateway run >> /Users/jameslin/.openclaw/logs/openclaw.log 2>&1 &
fi

# 保持网络活跃（防止休眠时断开）
# 使用 caffeinate 防止系统完全休眠，但允许屏幕关闭
caffeinate -dimsu &

echo "[$(date)] OpenClaw background service started" >> /Users/jameslin/.openclaw/logs/openclaw.log
