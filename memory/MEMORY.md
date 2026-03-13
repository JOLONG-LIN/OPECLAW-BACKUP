# OpenClaw Memory Index

## 核心规则
1. **分层记忆**: 本文件 ≤80 行，只存索引
2. **按需加载**: 详情在子目录，不主动加载
3. **日记分离**: daily/ 文件用 grep 搜索

## 索引目录

### Topics (话题) → `topics/`
| 文件 | 描述 |
|------|------|
| `feishu-config.md` | 飞书机器人配置 |
| `aliyun-model.md` | 阿里云模型配置 |
| `openclaw-setup.md` | OpenClaw 安装配置 |
| `multi-agent.md` | 多 Agent 协作配置 |
| `dual-agent-memory.md` | 双 Agent 记忆系统架构 |

### Projects (项目) → `projects/`
| 文件 | 描述 |
|------|------|
| `active.md` | 当前活跃项目 |

### Daily (日记) → `daily/`
- 格式：`YYYY-MM-DD.md`
- 搜索：`grep "关键词" ~/.openclaw/memory/daily/*.md`

## 读取协议
1. 每次 session 只读 `MEMORY.md`
2. 需要细节时按需读取子文件
3. 日记文件通过 grep 搜索

## 自我提升
- 每次交互后复盘效率/准确性
- 定期更新 topics/ 和 projects/
- 重要事件记录到 daily/

---
*最后更新：2026-03-11*
