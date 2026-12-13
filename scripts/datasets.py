# coding: utf-8
"""Arkvol 开放数据集清单（与站内 arkvol_data_api/passthrough.py 的 DATASETS 对齐）。

本文件只描述"有哪些数据"，不含业务逻辑。新增数据集时先在站内登记，再同步到这里。
"""

DATASET_DEFINITIONS = {
    'cn-alla-series': {
        'title': 'A股宽基 ETF 贪婪指数完整序列',
        'group': 'cn',
        'params': ('days',),
        'path_params': (),
    },
    'cn-analyze-60days': {
        'title': '60 日前对比分析',
        'group': 'cn',
        'params': (),
        'path_params': (),
    },
    'cn-etf-kline': {
        'title': '单只 ETF 分钟 K 线',
        'group': 'cn',
        'params': ('period', 'days'),
        'path_params': ('code',),
    },
    'cn-etf-leader-preview': {
        'title': 'ETF 领涨预览',
        'group': 'cn',
        'params': (),
        'path_params': (),
    },
    'cn-etf-quote': {
        'title': '单只 ETF 实时报价',
        'group': 'cn',
        'params': (),
        'path_params': ('code',),
    },
    'cn-etf-quotes': {
        'title': '场内 ETF 实时报价',
        'group': 'cn',
        'params': (),
        'path_params': (),
    },
    'cn-fund-detail': {
        'title': '单只基金的贪婪指数历史',
        'group': 'cn',
        'params': ('days',),
        'path_params': ('fund_code',),
    },
    'cn-fund-history': {
        'title': '单只基金历史净值',
        'group': 'cn',
        'params': ('days',),
        'path_params': ('fund_code',),
    },
    'cn-fund-long-backtest': {
        'title': '长期基金回测结果',
        'group': 'cn',
        'params': (),
        'path_params': (),
    },
    'cn-fund-long-data': {
        'title': '长期基金数据',
        'group': 'cn',
        'params': (),
        'path_params': (),
    },
    'cn-fund-long-tech-funds': {
        'title': '长期科技基金清单',
        'group': 'cn',
        'params': (),
        'path_params': (),
    },
    'cn-funds-greed-sectors': {
        'title': 'A股基金贪婪指数板块排行与全部基金明细',
        'group': 'cn',
        'params': (),
        'path_params': (),
    },
    'cn-ggbl-history': {
        'title': 'GGBL 全量历史',
        'group': 'cn',
        'params': ('days',),
        'path_params': (),
    },
    'cn-ggbl-list': {
        'title': 'GGBL 榜单',
        'group': 'cn',
        'params': (),
        'path_params': (),
    },
    'cn-ggbl-strategy': {
        'title': 'GGBL 实时策略',
        'group': 'cn',
        'params': (),
        'path_params': (),
    },
    'cn-gll-data': {
        'title': '场内 ETF 乖离率完整明细',
        'group': 'cn',
        'params': (),
        'path_params': (),
    },
    'cn-gll-status': {
        'title': 'ETF 乖离率状态数量统计',
        'group': 'cn',
        'params': (),
        'path_params': (),
    },
    'cn-low-52w': {
        'title': 'GGBL 标的 52 周价格区间快照',
        'group': 'cn',
        'params': (),
        'path_params': (),
    },
    'cn-low-52w-relations': {
        'title': '52 周低位与相关产品关系',
        'group': 'cn',
        'params': (),
        'path_params': (),
    },
    'cn-stocks': {
        'title': 'A 股标的清单',
        'group': 'cn',
        'params': (),
        'path_params': (),
    },
    'cn-tech-hardware-latest': {
        'title': '科技硬件 ETF 最新情绪',
        'group': 'cn',
        'params': (),
        'path_params': (),
    },
    'cn-tech-hardware-series': {
        'title': '科技硬件 ETF 贪婪指数序列',
        'group': 'cn',
        'params': ('days',),
        'path_params': (),
    },
    'cn-worst-funds': {
        'title': '弱势基金榜',
        'group': 'cn',
        'params': (),
        'path_params': (),
    },
    'cn-yongying-funds': {
        'title': '永赢基金数据',
        'group': 'cn',
        'params': (),
        'path_params': (),
    },
    'hk-cx-daily-change': {
        'title': '港股创新标的日变动',
        'group': 'hk',
        'params': (),
        'path_params': (),
    },
    'hk-cx-realtime': {
        'title': '港股创新标的实时价格',
        'group': 'hk',
        'params': (),
        'path_params': (),
    },
    'hk-mid-term-series': {
        'title': '港股中期贪婪序列',
        'group': 'hk',
        'params': ('days',),
        'path_params': (),
    },
    'hk-stock-data': {
        'title': '单只港股行情与指标',
        'group': 'hk',
        'params': (),
        'path_params': ('stock_code',),
    },
    'hk-stock-list': {
        'title': '港股标的清单',
        'group': 'hk',
        'params': (),
        'path_params': (),
    },
    'hk-top20': {
        'title': '港股 TOP20 行情',
        'group': 'hk',
        'params': (),
        'path_params': (),
    },
    'macro-commodities': {
        'title': '商品市场数据',
        'group': 'macro',
        'params': (),
        'path_params': (),
    },
    'macro-commodities-history': {
        'title': '商品历史序列',
        'group': 'macro',
        'params': ('days',),
        'path_params': (),
    },
    'macro-expand-china': {
        'title': 'A股基础行情',
        'group': 'macro',
        'params': (),
        'path_params': (),
    },
    'macro-expand-crypto': {
        'title': '加密货币行情',
        'group': 'macro',
        'params': (),
        'path_params': (),
    },
    'macro-expand-global': {
        'title': '全球宏观数据',
        'group': 'macro',
        'params': (),
        'path_params': (),
    },
    'macro-expand-overview': {
        'title': '全球宏观扩张概览',
        'group': 'macro',
        'params': (),
        'path_params': (),
    },
    'macro-gold-greed': {
        'title': '黄金贪婪指数序列',
        'group': 'macro',
        'params': ('days',),
        'path_params': (),
    },
    'macro-liquidity-coefficients': {
        'title': '流动性系数',
        'group': 'macro',
        'params': (),
        'path_params': (),
    },
    'macro-qq-daily': {
        'title': 'QQ 每日贪婪缓存',
        'group': 'macro',
        'params': (),
        'path_params': (),
    },
    'macro-qq-dates': {
        'title': 'QQ 回测可用日期',
        'group': 'macro',
        'params': (),
        'path_params': (),
    },
    'us-alla-us7-confirmations': {
        'title': '美股近期确认信号',
        'group': 'us',
        'params': (),
        'path_params': (),
    },
    'us-alla-us7-gold-pit': {
        'title': '黄金坑雷达历史',
        'group': 'us',
        'params': ('days',),
        'path_params': (),
    },
    'us-alla-us7-series': {
        'title': '美股七姐妹贪婪指数序列',
        'group': 'us',
        'params': ('days',),
        'path_params': (),
    },
    'us-alla-us7-valuation-history': {
        'title': '美股七姐妹估值历史',
        'group': 'us',
        'params': ('days',),
        'path_params': (),
    },
    'us-alla-us7-valuations': {
        'title': '美股七姐妹估值快照',
        'group': 'us',
        'params': (),
        'path_params': (),
    },
    'us-korea-semiconductor': {
        'title': '韩国半导体指数序列',
        'group': 'us',
        'params': ('days',),
        'path_params': (),
    },
    'us-lc-us7-ranking': {
        'title': '美股七姐妹综合排名',
        'group': 'us',
        'params': (),
        'path_params': (),
    },
    'us-top-volume': {
        'title': '美股成交额榜',
        'group': 'us',
        'params': (),
        'path_params': (),
    },
    'us-top20': {
        'title': '美股 TOP20 行情',
        'group': 'us',
        'params': (),
        'path_params': (),
    },
    'us5-greed-chart': {
        'title': '单只美股贪婪指数曲线',
        'group': 'us',
        'params': ('days',),
        'path_params': ('ticker',),
    },
    'us5-greed-latest': {
        'title': '美股五标的贪婪指数最新值',
        'group': 'us',
        'params': (),
        'path_params': (),
    },
    'us5-greed-stocks': {
        'title': '美股五标的清单',
        'group': 'us',
        'params': (),
        'path_params': (),
    },
    'us7-long-term': {
        'title': '美股七姐妹长期指标排名',
        'group': 'us',
        'params': (),
        'path_params': (),
    },
    'us7-rotation': {
        'title': '美股七姐妹轮动数据',
        'group': 'us',
        'params': (),
        'path_params': (),
    },
    'us7-stocks': {
        'title': '美股七姐妹价格与分位',
        'group': 'us',
        'params': (),
        'path_params': (),
    },
}


def validate_dataset(name):
    if name not in DATASET_DEFINITIONS:
        allowed = ', '.join(sorted(DATASET_DEFINITIONS))
        raise ValueError(f'未知数据集 {name}，可选值：{allowed}')
    return name


def datasets_by_group():
    grouped = {}
    for name, meta in DATASET_DEFINITIONS.items():
        grouped.setdefault(meta['group'], []).append(name)
    return {group: sorted(names) for group, names in sorted(grouped.items())}
