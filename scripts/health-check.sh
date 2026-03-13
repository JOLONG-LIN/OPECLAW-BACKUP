#!/bin/bash
# OpenClaw 健康检查和自动恢复脚本

LOG_DIR="/Users/jameslin/.openclaw/logs"
LAUNCHD_PLIST="/Users/jameslin/Library/LaunchAgents/com.openclaw.daemon.plist"
LOG_FILE="/tmp/openclaw/openclaw-$(date +%Y-%m-%d).log"
BACKUP_SCRIPT="/Users/jameslin/.openclaw/scripts/backup-memory.sh"

echo "[$(date '+%Y-%m-%d %H:%M:%S')] Running health check..."

# 1. 检查 gateway 进程是否存在
if ! pgrep -f "openclaw-gateway" > /dev/null; then
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] ERROR: Gateway process not found. Restarting..."
    # 重启前先备份记忆
    "$BACKUP_SCRIPT" >> "$LOG_DIR/backup.log" 2>&1
    launchctl unload "$LAUNCHD_PLIST" 2>/dev/null
    sleep 2
    launchctl load "$LAUNCHD_PLIST"
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] Gateway restarted."
    exit 0
fi

# 2. 检查日志是否长时间未更新（超过 5 分钟无新日志）
if [ -f "$LOG_FILE" ]; then
    LAST_MOD=$(stat -f "%m" "$LOG_FILE" 2>/dev/null)
    NOW=$(date +%s)
    if [ -n "$LAST_MOD" ]; then
        AGE=$((NOW - LAST_MOD))
        if [ $AGE -gt 300 ]; then
            echo "[$(date '+%Y-%m-%d %H:%M:%S')] WARNING: Log file not updated for $AGE seconds. Gateway may be stuck."
        fi
    fi
fi

# 3. 检查是否有 "dispatching" 但长时间没有 "dispatch complete"
# 这表示消息处理卡住了
if [ -f "$LOG_FILE" ]; then
    # 获取最近 100 行日志
    RECENT_LOGS=$(tail -100 "$LOG_FILE" 2>/dev/null)

    # 检查是否有 dispatching 但没有 complete
    DISPATCHING_COUNT=$(echo "$RECENT_LOGS" | grep -c "dispatching to agent" 2>/dev/null || true)
    COMPLETE_COUNT=$(echo "$RECENT_LOGS" | grep -c "dispatch complete" 2>/dev/null || true)
    DISPATCHING_COUNT=${DISPATCHING_COUNT:-0}
    COMPLETE_COUNT=${COMPLETE_COUNT:-0}

    if [ "$DISPATCHING_COUNT" -gt "$COMPLETE_COUNT" ] 2>/dev/null && [ "$DISPATCHING_COUNT" -gt 3 ] 2>/dev/null; then
        echo "[$(date '+%Y-%m-%d %H:%M:%S')] WARNING: Multiple stuck dispatches detected ($DISPATCHING_COUNT dispatching vs $COMPLETE_COUNT complete). Restarting gateway..."
        launchctl unload "$LAUNCHD_PLIST" 2>/dev/null
        sleep 2
        launchctl load "$LAUNCHD_PLIST"
        echo "[$(date '+%Y-%m-%d %H:%M:%S')] Gateway restarted due to stuck dispatches."
    fi
fi

# 4. 检查 WebSocket 连接状态
if ! grep -q "ws client ready" "$LOG_FILE" 2>/dev/null; then
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] WARNING: WebSocket not ready. Checking..."
fi

# 5. 检查是否有 orphaned message 警告（表示处理失败）
ORPHAN_COUNT=$(tail -50 "$LOG_FILE" 2>/dev/null | grep -c "Removed orphaned user message" || true)
ORPHAN_COUNT=${ORPHAN_COUNT:-0}
if [ "$ORPHAN_COUNT" -gt 0 ] 2>/dev/null; then
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] NOTICE: $ORPHAN_COUNT orphaned message(s) detected. This may indicate API issues."
fi

echo "[$(date '+%Y-%m-%d %H:%M:%S')] Health check complete. Gateway is running."
