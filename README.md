## 简洁版（100字以内）

**GitHub Trending 智能报告工具**

实时抓取 GitHub 热门项目榜单，支持按编程语言、时间范围（今日/本周/本月）、自然语言筛选，输出结构化 JSON 或 Markdown 报告，包含星数、趋势分析、功能解读。

---

## 详细说明

# 功能简介

GitHub Trending 智能报告工具，通过抓取 GitHub 官方趋势页面数据，生成结构化的热门项目情报报告。

## 适用场景

- 追踪技术趋势，了解当前最热门的开源项目
- 按编程语言筛选（如 Python、Go、Rust）
- 按时间维度分析（今日/本周/本月增长趋势）
- 按自然语言筛选（中文/英文仓库）
- 获取竞品分析数据
- 技术选型参考

## 不适用场景

- 需要实时推送/定时任务（需自行扩展）
- 需要项目代码分析（仅提供元数据）
- 离线环境使用（依赖网络请求 GitHub）
- 需要搜索特定关键词（不是搜索工具）

## 依赖要求

```
Python >= 3.8
标准库：argparse, json, re, urllib, html.parser, datetime
无需第三方依赖
```

---

# 快速开始

```bash
# 进入项目目录
cd /Users/liuwei53/Desktop/project/github-trending

# 获取今日 Python 热门榜单（JSON 格式）
python3 scripts/fetch_trending.py --language python --since daily --limit 10 --format json

# 获取本周 Go 语言热门榜单
python3 scripts/fetch_trending.py --language go --since weekly --limit 10

# 获取本月中文仓库
python3 scripts/fetch_trending.py --since monthly --spoken-language zh --limit 10

# 直接输出 Markdown 表格
python3 scripts/fetch_trending.py --language rust --since daily --format markdown
```

---

# 使用方式

## 输入格式

```bash
python3 scripts/fetch_trending.py [OPTIONS]
```

| 参数 | 说明 | 可选值 | 默认值 |
|------|------|--------|--------|
| `--since` | 时间范围 | `daily`, `weekly`, `monthly` | `daily` |
| `--language` | 编程语言 | Python, Go, Rust 等 | 全语言 |
| `--spoken-language` | 自然语言 | `zh`（中文）, `en`（英文） | 不限 |
| `--limit` | 返回数量 | 1-100 | 10 |
| `--format` | 输出格式 | `json`, `markdown` | `json` |

## 输出示例

**JSON 输出：**
```json
{
  "date": "2026-04-28",
  "since": "daily",
  "language": "python",
  "repositories": [
    {
      "repo": "ollama/ollama",
      "url": "https://github.com/ollama/ollama",
      "description": "Get up and running with Llama 3.3...",
      "language": "Go",
      "total_stars": 141021,
      "forks": 12356,
      "current_period_stars": 3206,
      "rank": 1
    }
  ]
}
```

**Markdown 输出：**
```markdown
| # | Repo | Total Stars | Today | Lang | Description |
|---|------|-------------|-------|------|-------------|
| 1 | ollama/ollama | 141,021 | +3,206 | Go | Get up and running... |
```

---

# 故障排除

| 问题 | 解决方案 |
|------|----------|
| `URLError: <urlopen error>` | 检查网络连接，或 GitHub 是否可访问 |
| `ValueError: since must be one of` | `--since` 参数值错误，应为 `daily/weekly/monthly` |
| 返回空列表 | 可能 GitHub 页面结构变更，或筛选条件无结果 |
| 中文仓库过滤无效 | 确认使用 `--spoken-language zh`（小写） |

---

# 经典案例

| 场景 | 命令 |
|------|------|
| 每日技术早报 | `python3 scripts/fetch_trending.py --since daily --limit 10` |
| Python 本周趋势 | `python3 scripts/fetch_trending.py --language python --since weekly --limit 10` |
| 中文 AI 项目 | `python3 scripts/fetch_trending.py --language python --spoken-language zh --since monthly` |
| Rust 新兴项目 | `python3 scripts/fetch_trending.py --language rust --since monthly --limit 5` |
| 导出 JSON 供程序处理 | `python3 scripts/fetch_trending.py --format json > trending.json` |