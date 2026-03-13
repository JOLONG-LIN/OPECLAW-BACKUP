#!/bin/bash
# OpenClaw 记忆备份脚本
# 每天备份 memory 文件，防止意外重置

BACKUP_DIR="/Users/jameslin/.openclaw/backups"
WORKSPACE_MAIN="/Users/jameslin/.openclaw/workspace/main"
WORKSPACE_CLAUDE="/Users/jameslin/.openclaw/workspace/claude-code"
DATE=$(date +%Y-%m-%d_%H-%M-%S)

echo "[$(date '+%Y-%m-%d %H:%M:%S')] Starting memory backup..."

# 创建备份目录
mkdir -p "$BACKUP_DIR/main/memory"
mkdir -p "$BACKUP_DIR/claude-code/memory"

# 备份 main agent memory
if [ -d "$WORKSPACE_MAIN/memory" ]; then
    cp -r "$WORKSPACE_MAIN/memory/"* "$BACKUP_DIR/main/memory/" 2>/dev/null
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] Backed up main agent memory"
fi

# 备份 claude-code agent memory
if [ -d "$WORKSPACE_CLAUDE/memory" ]; then
    cp -r "$WORKSPACE_CLAUDE/memory/"* "$BACKUP_DIR/claude-code/memory/" 2>/dev/null
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] Backed up claude-code agent memory"
fi

# 备份 workspace 根目录的重要文件
for file in SOUL.md AGENTS.md TOOLS.md USER.md IDENTITY.md MEMORY.md RESPONSE.md; do
    if [ -f "$WORKSPACE_MAIN/$file" ]; then
        cp "$WORKSPACE_MAIN/$file" "$BACKUP_DIR/main/" 2>/dev/null
    fi
    if [ -f "$WORKSPACE_CLAUDE/$file" ]; then
        cp "$WORKSPACE_CLAUDE/$file" "$BACKUP_DIR/claude-code/" 2>/dev/null
    fi
done

# 清理超过 7 天的备份
find "$BACKUP_DIR" -name "*.md" -mtime +7 -delete 2>/dev/null

echo "[$(date '+%Y-%m-%d %H:%M:%S')] Backup complete"
