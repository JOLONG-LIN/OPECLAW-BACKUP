#!/bin/bash
# OpenClaw GitHub 备份脚本
# 将所有配置文件和记忆备份到 GitHub 仓库

set -e

BACKUP_ROOT="/Users/jameslin/.openclaw"
BACKUP_DEST="$BACKUP_ROOT/github-backup"
LOG_FILE="$BACKUP_ROOT/logs/github-backup.log"
REPO_URL="git@github.com:JOLONG-LIN/OPECLAW-BACKUP.git"

log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a "$LOG_FILE"
}

log "=== 开始 GitHub 备份 ==="

# 1. 创建备份目录
mkdir -p "$BACKUP_DEST"

# 2. 备份核心配置文件
log "备份核心配置文件..."
cp "$BACKUP_ROOT/openclaw.json" "$BACKUP_DEST/openclaw.json"
cp "$BACKUP_ROOT/.env" "$BACKUP_DEST/.env.example" 2>/dev/null || cp "$BACKUP_ROOT/.env.example" "$BACKUP_DEST/.env.example"

# 3. 备份 memory 目录（如果有）
if [ -d "$BACKUP_ROOT/memory" ]; then
    log "备份全局 memory..."
    cp -r "$BACKUP_ROOT/memory" "$BACKUP_DEST/memory"
fi

# 4. 备份主 agent (main) 的所有数据
if [ -d "$BACKUP_ROOT/workspace/main" ]; then
    log "备份 main agent..."
    mkdir -p "$BACKUP_DEST/agents/main"
    cp -r "$BACKUP_ROOT/workspace/main"/* "$BACKUP_DEST/agents/main/" 2>/dev/null || true
fi

# 5. 备份 claude-code agent 的所有数据
if [ -d "$BACKUP_ROOT/workspace/claude-code" ]; then
    log "备份 claude-code agent..."
    mkdir -p "$BACKUP_DEST/agents/claude-code"
    cp -r "$BACKUP_ROOT/workspace/claude-code"/* "$BACKUP_DEST/agents/claude-code/" 2>/dev/null || true
fi

# 6. 备份 scripts 目录
if [ -d "$BACKUP_ROOT/scripts" ]; then
    log "备份 scripts..."
    cp -r "$BACKUP_ROOT/scripts" "$BACKUP_DEST/scripts"
fi

# 7. 备份备份目录（双重保险）
if [ -d "$BACKUP_ROOT/backups" ]; then
    log "备份 backups..."
    cp -r "$BACKUP_ROOT/backups" "$BACKUP_DEST/backups-archive"
fi

# 8. 备份重要文档
for doc in "MEMORY-BACKUP-SYSTEM.md" "CONFIG-UPDATE-SUMMARY.md" "OPTIMIZATION_SUMMARY.md" "BUGFIX-FEISHU-MESSAGE.md"; do
    if [ -f "$BACKUP_ROOT/$doc" ]; then
        cp "$BACKUP_ROOT/$doc" "$BACKUP_DEST/docs/" 2>/dev/null || mkdir -p "$BACKUP_DEST/docs" && cp "$BACKUP_ROOT/$doc" "$BACKUP_DEST/docs/"
    fi
done

# 9. 创建时间戳标记
echo "备份时间：$(date '+%Y-%m-%d %H:%M:%S')" > "$BACKUP_DEST/BACKUP-TIMESTAMP.md"
echo "仓库地址：$REPO_URL" >> "$BACKUP_DEST/BACKUP-TIMESTAMP.md"

# 10. Git 提交并推送
cd "$BACKUP_DEST"

if [ ! -d ".git" ]; then
    log "初始化 git 仓库..."
    git init
    git remote add origin "$REPO_URL" 2>/dev/null || git remote set-url origin "$REPO_URL"
fi

git add -A
git commit -m "Backup: $(date '+%Y-%m-%d %H:%M:%S')" || log "No changes to commit"

log "推送到 GitHub..."
git push -u origin main 2>/dev/null || git push -u origin master || log "推送失败，请检查网络连接和 SSH 密钥"

log "=== 备份完成 ==="

# 显示备份大小
BACKUP_SIZE=$(du -sh "$BACKUP_DEST" | cut -f1)
log "备份大小：$BACKUP_SIZE"
