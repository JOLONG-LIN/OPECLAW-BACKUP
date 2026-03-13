#!/bin/bash
# OpenClaw 消息监控和自动恢复脚本

LOG_FILE="/tmp/openclaw/openclaw-$(date +%Y-%m-%d).log"
LAST_MESSAGE_TIME_FILE="/tmp/openclaw/.last_message_time"
MAX_SILENT_SECONDS=120  # 2 分钟无响应则重启
BACKUP_SCRIPT="/Users/jameslin/.openclaw/scripts/backup-memory.sh"

# 记录收到消息的时间
track_message() {
    date +%s > "$LAST_MESSAGE_TIME_FILE"
}

# 检查是否有卡住的消息处理
check_stuck() {
    if [ -f "$LAST_MESSAGE_TIME_FILE" ]; then
        LAST_TIME=$(cat "$LAST_MESSAGE_TIME_FILE")
        NOW=$(date +%s)
        DIFF=$((NOW - LAST_TIME))

        if [ $DIFF -gt $MAX_SILENT_SECONDS ]; then
            echo "[$(date)] Warning: No message processing completed for $DIFF seconds. Backing up memory and restarting..." >> /Users/jameslin/.openclaw/logs/watchdog.log
            # 重启前先备份记忆
            "$BACKUP_SCRIPT" >> /Users/jameslin/.openclaw/logs/backup.log 2>&1
            launchctl unload /Users/jameslin/Library/LaunchAgents/com.openclaw.daemon.plist
            sleep 2
            launchctl load /Users/jameslin/Library/LaunchAgents/com.openclaw.daemon.plist
            echo "[$(date)] Gateway restarted with memory backup" >> /Users/jameslin/.openclaw/logs/watchdog.log
        fi
    fi
}

# 监控日志中的消息活动
tail -F "$LOG_FILE" 2>/dev/null | while read line; do
    if echo "$line" | grep -q "received message"; then
        track_message
    elif echo "$line" | grep -q "dispatch complete"; then
        # 处理完成，重置计时器
        date +%s > "$LAST_MESSAGE_TIME_FILE"
    fi
done &

WATCHER_PID=$!
echo "Message watcher started with PID $WATCHER_PID"

# 每分钟检查一次
while true; do
    check_stuck
    sleep 60
done
