#!/bin/bash
# OpenClaw 后台服务管理脚本

LOG_DIR="/Users/jameslin/.openclaw/logs"
LAUNCHD_PLIST="/Users/jameslin/Library/LaunchAgents/com.openclaw.daemon.plist"

case "$1" in
    start)
        echo "Starting OpenClaw background service..."
        launchctl load "$LAUNCHD_PLIST" 2>&1
        echo "Done! OpenClaw will now run in background."
        ;;
    stop)
        echo "Stopping OpenClaw background service..."
        launchctl unload "$LAUNCHD_PLIST" 2>&1
        pkill -f "openclaw.*gateway"
        echo "OpenClaw background service stopped."
        ;;
    restart)
        echo "Restarting OpenClaw background service..."
        launchctl unload "$LAUNCHD_PLIST" 2>&1
        sleep 1
        launchctl load "$LAUNCHD_PLIST" 2>&1
        echo "Done!"
        ;;
    status)
        if launchctl list | grep -q "com.openclaw.daemon"; then
            echo "✓ OpenClaw background service is RUNNING"
        else
            echo "✗ OpenClaw background service is NOT running"
        fi

        if pgrep -f "openclaw.*gateway" > /dev/null; then
            echo "✓ OpenClaw Gateway process is active"
        else
            echo "✗ OpenClaw Gateway process NOT found"
        fi

        echo ""
        echo "Recent logs:"
        tail -5 "$LOG_DIR/openclaw.log" 2>/dev/null || echo "No logs yet"
        ;;
    logs)
        tail -f "$LOG_DIR/openclaw.log" "$LOG_DIR/openclaw-error.log" 2>/dev/null
        ;;
    *)
        echo "Usage: $0 {start|stop|restart|status|logs}"
        echo ""
        echo "Commands:"
        echo "  start   - Start OpenClaw background service"
        echo "  stop    - Stop OpenClaw background service"
        echo "  restart - Restart OpenClaw background service"
        echo "  status  - Check service status"
        echo "  logs    - View live logs"
        exit 1
        ;;
esac
