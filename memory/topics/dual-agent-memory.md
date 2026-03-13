# 双 Agent 记忆系统架构

## 目录结构

```
~/.openclaw/workspace/
├── main/                    # OpenClaw Assistant (通用助手)
│   └── memory/
│       ├── MEMORY.md        # 主索引 (≤80 行)
│       ├── review-log.md    # 复盘日志
│       ├── topics/          # 话题详情
│       │   ├── user-preferences.md
│       │   └── common-tasks.md
│       ├── projects/        # 项目详情
│       │   └── active.md
│       ├── daily/           # 日记 (grep 搜索)
│       │   └── YYYY-MM-DD.md
│       └── skills/
│           └── self-improve/
│               └── SKILL.md
│
└── claude-code/             # Claude Code (代码专家)
    └── memory/
        ├── MEMORY.md        # 主索引 (≤80 行)
        ├── review-log.md    # 复盘日志
        ├── topics/          # 话题详情
        │   ├── coding-standards.md
        │   ├── project-context.md
        │   └── tech-stack.md
        ├── projects/        # 项目详情
        │   └── active.md
        ├── daily/           # 日记 (grep 搜索)
        │   └── YYYY-MM-DD.md
        └── skills/
            └── self-improve/
                └── SKILL.md
```

## 记忆三原则

### 第一原则：分层记忆 + 严格控制大小
- 每个代理的 `MEMORY.md` ≤80 行
- 只存储索引和关键规则
- 详情拆分为 topics/、projects/、daily/
- 每次只加载 MEMORY.md，按需读取详情
- 日记文件用 grep 搜索，不主动加载

### 第二原则：主动学习
- 每次交互后复盘效率/准确性
- 使用 self-improve 技能
- 更新对应 topic 文件

### 第三原则：自我复盘
- 记录到 review-log.md
- 重要事件记录到 daily/
- 定期更新 topics/ 和 projects/

## 记忆隔离

| 代理 | 记忆路径 | 用途 |
|------|---------|------|
| `main` | `~/.openclaw/workspace/main/memory/` | 通用助手记忆 |
| `claude-code` | `~/.openclaw/workspace/claude-code/memory/` | 代码专家记忆 |

两个代理的记忆完全隔离，互不干扰。

## 协作流程

1. 用户向任一代理发送消息
2. 代理加载自己的 MEMORY.md
3. 需要协作时使用 sessions_send
4. 另一个代理收到请求，加载自己的记忆
5. 完成任务后返回结果

## 效率优势

- 每次 session 只读 ~40 行的 MEMORY.md
- 详情文件按需读取
- 日记用 grep 搜索，不占用 context
- 双代理记忆隔离，避免污染
