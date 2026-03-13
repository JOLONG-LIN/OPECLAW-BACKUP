#!/bin/bash
# OpenClaw 记忆恢复脚本
# 从备份恢复 memory 文件

BACKUP_DIR="/Users/jameslin/.openclaw/backups"
WORKSPACE_MAIN="/Users/jameslin/.openclaw/workspace/main"
WORKSPACE_CLAUDE="/Users/jameslin/.openclaw/workspace/claude-code"

echo "=== OpenClaw Memory Recovery ==="
echo ""

# 查找最新的备份
LATEST_MAIN=$(ls -t "$BACKUP_DIR/main/memory/"*.md 2>/dev/null | head -1)
LATEST_CLAUDE=$(ls -t "$BACKUP_DIR/claude-code/memory/"*.md 2>/dev/null | head -1)

if [ -z "$LATEST_MAIN" ] && [ -z "$LATEST_CLAUDE" ]; then
    echo "ERROR: No backup files found in $BACKUP_DIR"
    exit 1
fi

echo "Found backups:"
echo "  Main: $LATEST_MAIN"
echo "  Claude-Code: $LATEST_CLAUDE"
echo ""

# 恢复 main agent
if [ -n "$LATEST_MAIN" ]; then
    echo "Restoring main agent memory..."
    cp -r "$BACKUP_DIR/main/memory/"* "$WORKSPACE_MAIN/memory/" 2>/dev/null
    cp "$BACKUP_DIR/main/"*.md "$WORKSPACE_MAIN/" 2>/dev/null
    echo "  ✓ Main agent restored"
fi

# 恢复 claude-code agent
if [ -n "$LATEST_CLAUDE" ]; then
    echo "Restoring claude-code agent memory..."
    cp -r "$BACKUP_DIR/claude-code/memory/"* "$WORKSPACE_CLAUDE/memory/" 2>/dev/null
    cp "$BACKUP_DIR/claude-code/"*.md "$WORKSPACE_CLAUDE/" 2>/dev/null
    echo "  ✓ Claude-code agent restored"
fi

echo ""
echo "Recovery complete! Please restart the gateway:"
echo "  ~/.openclaw/scripts/manage.sh restart"
