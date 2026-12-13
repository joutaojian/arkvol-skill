# Arkvol 数据参考

每个接口返回 `{ "code": 0, "data": ..., "msg": "" }`。`data` 包含：

- `page`、`route`、`title`、`as_of`
- `sentiment_score`、`sentiment_label`、`summary`
- `page_text`：页面简介、区块文字、指标定义、解释规则和提示
- `metrics`、`items`：便于快速读取的统一摘要索引
- `source_page_apis`：原页面只读数据来源
- `cache`：快照版本、构建时间、数据日期和响应视图

端点映射：

| 页面 | 端点 |
|---|---|
| `alla` | `/api/data/alla` |
| `alla-tech` | `/api/data/alla-tech` |
| `funds-greed` | `/api/data/funds-greed` |
| `gll` | `/api/data/gll` |
| `greed-mid-term` | `/api/data/greed/mid-term` |
| `us7-rotation` | `/api/data/us7-rotation` |
| `global-capital-flow` | `/api/data/global-capital-flow` |
| `debt` | `/api/data/debt` |
| `low-52w-leverage` | `/api/data/low-52w-leverage` |

所有请求使用 Header `X-API-Key: arkvol-sk-...`。客户端默认请求 `view=full`；`--view summary` 可用于轻量查询。`summary` 是当期结论，`page_text` 是数据语义和计算口径，`metrics` 和 `items` 提供最新明细，`series` 和 `original_page_data` 提供完整分析上下文。

`scripts/query.py --json` 直接输出完整接口响应，不再使用本地字段白名单。智能体可以使用完整数据做筛选、排名、预测、估值、目标价和策略分析，但不得输出具体证券买入/卖出推荐或荐股名单。

## Skill 版本检查

- 端点：`GET /api/data/skill-version`
- 请求头：`X-Arkvol-Skill-Version: <VERSION 文件内容>`
- 响应字段：`current_version`、`latest_version`、`minimum_supported_version`、`update_available`、`update_required`、`repository_url`
- 响应头：`X-Arkvol-Skill-Latest-Version`、`X-Arkvol-Skill-Update-Available`、`X-Arkvol-Skill-Update-Url`

版本检查端点返回结构化状态。正常数据端点发现 `update_required: true` 时返回 HTTP `426`，响应 `msg` 以 `ARKVOL_SKILL_UPDATE_REQUIRED` 开头，并在 `data.skill_update` 中提供版本和仓库地址。缺少版本头时按旧版处理；0.3.0 以前的客户端会被标记为不受支持，任何低于最新版本的客户端都无法继续获取行情数据。

## 开放数据集（0.4.0 起）

共 55 个，按分组列出。用 `query.py --dataset <name>` 调用，`--param k=v` 传参。

### A 股

| 数据集 | 说明 | 必填参数 | 可选参数 |
| --- | --- | --- | --- |
| `cn-alla-series` | A股宽基 ETF 贪婪指数完整序列 | — | `days` |
| `cn-analyze-60days` | 60 日前对比分析 | — | — |
| `cn-etf-kline` | 单只 ETF 分钟 K 线 | `code` | `period`, `days` |
| `cn-etf-leader-preview` | ETF 领涨预览 | — | — |
| `cn-etf-quote` | 单只 ETF 实时报价 | `code` | — |
| `cn-etf-quotes` | 场内 ETF 实时报价 | — | — |
| `cn-fund-detail` | 单只基金的贪婪指数历史 | `fund_code` | `days` |
| `cn-fund-history` | 单只基金历史净值 | `fund_code` | `days` |
| `cn-fund-long-backtest` | 长期基金回测结果 | — | — |
| `cn-fund-long-data` | 长期基金数据 | — | — |
| `cn-fund-long-tech-funds` | 长期科技基金清单 | — | — |
| `cn-funds-greed-sectors` | A股基金贪婪指数板块排行与全部基金明细 | — | — |
| `cn-ggbl-history` | GGBL 全量历史 | — | `days` |
| `cn-ggbl-list` | GGBL 榜单 | — | — |
| `cn-ggbl-strategy` | GGBL 实时策略 | — | — |
| `cn-gll-data` | 场内 ETF 乖离率完整明细 | — | — |
| `cn-gll-status` | ETF 乖离率状态数量统计 | — | — |
| `cn-low-52w` | GGBL 标的 52 周价格区间快照 | — | — |
| `cn-low-52w-relations` | 52 周低位与相关产品关系 | — | — |
| `cn-stocks` | A 股标的清单 | — | — |
| `cn-tech-hardware-latest` | 科技硬件 ETF 最新情绪 | — | — |
| `cn-tech-hardware-series` | 科技硬件 ETF 贪婪指数序列 | — | `days` |
| `cn-worst-funds` | 弱势基金榜 | — | — |
| `cn-yongying-funds` | 永赢基金数据 | — | — |

### 港股

| 数据集 | 说明 | 必填参数 | 可选参数 |
| --- | --- | --- | --- |
| `hk-cx-daily-change` | 港股创新标的日变动 | — | — |
| `hk-cx-realtime` | 港股创新标的实时价格 | — | — |
| `hk-mid-term-series` | 港股中期贪婪序列 | — | `days` |
| `hk-stock-data` | 单只港股行情与指标 | `stock_code` | — |
| `hk-stock-list` | 港股标的清单 | — | — |
| `hk-top20` | 港股 TOP20 行情 | — | — |

### 宏观 / 商品 / 流动性

| 数据集 | 说明 | 必填参数 | 可选参数 |
| --- | --- | --- | --- |
| `macro-commodities` | 商品市场数据 | — | — |
| `macro-commodities-history` | 商品历史序列 | — | `days` |
| `macro-expand-china` | A股基础行情 | — | — |
| `macro-expand-crypto` | 加密货币行情 | — | — |
| `macro-expand-global` | 全球宏观数据 | — | — |
| `macro-expand-overview` | 全球宏观扩张概览 | — | — |
| `macro-gold-greed` | 黄金贪婪指数序列 | — | `days` |
| `macro-liquidity-coefficients` | 流动性系数 | — | — |
| `macro-qq-daily` | QQ 每日贪婪缓存 | — | — |
| `macro-qq-dates` | QQ 回测可用日期 | — | — |

### 美股

| 数据集 | 说明 | 必填参数 | 可选参数 |
| --- | --- | --- | --- |
| `us-alla-us7-confirmations` | 美股近期确认信号 | — | — |
| `us-alla-us7-gold-pit` | 黄金坑雷达历史 | — | `days` |
| `us-alla-us7-series` | 美股七姐妹贪婪指数序列 | — | `days` |
| `us-alla-us7-valuation-history` | 美股七姐妹估值历史 | — | `days` |
| `us-alla-us7-valuations` | 美股七姐妹估值快照 | — | — |
| `us-korea-semiconductor` | 韩国半导体指数序列 | — | `days` |
| `us-lc-us7-ranking` | 美股七姐妹综合排名 | — | — |
| `us-top-volume` | 美股成交额榜 | — | — |
| `us-top20` | 美股 TOP20 行情 | — | — |
| `us5-greed-chart` | 单只美股贪婪指数曲线 | `ticker` | `days` |
| `us5-greed-latest` | 美股五标的贪婪指数最新值 | — | — |
| `us5-greed-stocks` | 美股五标的清单 | — | — |
| `us7-long-term` | 美股七姐妹长期指标排名 | — | — |
| `us7-rotation` | 美股七姐妹轮动数据 | — | — |
| `us7-stocks` | 美股七姐妹价格与分位 | — | — |

