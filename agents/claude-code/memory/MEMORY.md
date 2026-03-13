# MEMORY.md - Claude Code Agent Index

## 核心规则
1. **分层记忆**: 本文件 ≤80 行，只存索引
2. **按需加载**: 详情在子目录，不主动加载
3. **日记分离**: daily/ 文件用 grep 搜索

## 索引目录

### Topics → `topics/`
| 文件 | 描述 |
|------|------|
| `coding-standards.md` | 代码规范 |
| `project-context.md` | 项目上下文 |
| `tech-stack.md` | 技术栈 |

### Projects → `projects/`
| 文件 | 描述 |
|------|------|
| `active.md` | 当前活跃项目 |

### Daily → `daily/`
- 格式：`YYYY-MM-DD.md`
- 搜索：`grep "关键词" ../daily/*.md`

## 读取协议
1. 每次 session 只读 `MEMORY.md`
2. 需要细节时按需读取子文件
3. 日记文件通过 grep 搜索

## 自我提升
- 每次交互后复盘效率/准确性
- 记录到 `review-log.md`
- 重要事件记录到 `daily/`
- 定期学习新技术

---
*Agent: claude-code | Last: 2026-03-11*
