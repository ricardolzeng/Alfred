---
name: alfred-v1
label: Alfred v1 亚马逊全维度监控
description: Ricardo Zeng 自研的亚马逊全维度智能监控系统。执行 Keepa API 价格/Buybox/BSR 监控、SerpAPI SEO 排名追踪、价格合规告警（MSRP/MAP/推广价）、Buybox 丢失检测、低价跟卖检测、Listing 消失检测（数据新鲜度）、Title/Bullet Points 变更检测。触发词：全维度监控、Alfred、监控告警、价格合规、Buybox 监控、SEO 排名、跟卖检测、Listing 消失。
---

# Alfred v1 — 亚马逊全维度智能监控系统

## 概述

Ricardo Zeng 自研的亚马逊全维度智能监控系统，集成 Keepa API 和 SerpAPI，支持价格合规、Buybox、SEO 排名等多维度监控告警，并通过飞书机器人推送结构化报告。

---

## 一、Keepa API 数据字段速查（AI Agent 取数指南）

### 1.1 API 基本信息

- **端点**: `https://api.keepa.com/product`
- **方法**: GET
- **认证**: `key` 参数（API Key）
- **文档**: https://keepa.com/#!discuss/t/keppa-api/15

### 1.2 请求参数

| 参数 | 必填 | 说明 | 示例 |
|------|------|------|------|
| `key` | 是 | API Key | `1kaibu8as8hstcle5n9kem768qoa2n4ds6fr7ktan56q8ba06kjo21pmj70ohm9i` |
| `domain` | 是 | 站点 ID（1=com, 2=co.uk, 3=de, 4=fr, 5=co.jp, 6=ca, 8=it, 9=es, 10=in） | `3` |
| `asin` | 是 | ASIN 或 ASIN 列表（逗号分隔，最多 100 个） | `B0DJ71KZXF` |
| `offers` | 否 | 返回的 Offer 数量（0=不返回，最大 100） | `20` |
| `history` | 否 | 是否返回 csv 时序数据（0=否, 1=是） | `1` |
| `stats` | 否 | 是否返回统计摘要（0=否, 1=是） | `0` |
| `buybox` | 否 | 是否返回 Buybox 信息（0=否, 1=是） | `1` |
| `rating` | 否 | 是否返回评分（0=否, 1=是） | `0` |

### 1.3 响应结构

```json
{
  "products": [
    {
      "asin": "B0DJ71KZXF",
      "title": "产品标题",
      "brand": "品牌",
      "features": ["卖点1", "卖点2"],
      "imagesCSV": "https://...",
      "lastUpdate": 8123456,
      "csv": [ [/* 时序数据 */], [/* 时序数据 */], ... ],
      "offers": [ { /* Offer 对象 */ }, ... ],
      "stats": { /* 统计摘要 */ }
    }
  ]
}
```

### 1.4 csv 时序数据索引（核心！）

`csv` 是一个数组，每个元素是一条时序数据。**索引说明**：

| 索引 | 名称 | 说明 | 数据格式 |
|------|------|------|----------|
| **0** | **Amazon 自营价格** | Amazon 作为卖家时的 New 价格 | `[timestamp, price, timestamp, price, ...]` |
| **1** | **NEW 第三方价格** | Marketplace 全新品价格（第三方最低新品价） | `[timestamp, price, timestamp, price, ...]` |
| 2 | 销量（30天） | 近 30 天销量估计 | `[timestamp, sales, timestamp, sales, ...]` |
| 3 | 销量（90天） | 近 90 天销量估计 | `[timestamp, sales, timestamp, sales, ...]` |
| 4 | 销量（180天） | 近 180 天销量估计 | `[timestamp, sales, timestamp, sales, ...]` |
| 5 | 销量（365天） | 近 365 天销量估计 | `[timestamp, sales, timestamp, sales, ...]` |
| 6 | **BSR** | 销售排名（Best Sellers Rank） | `[timestamp, rank, timestamp, rank, ...]` |
| 7 | Buybox 价格 | Buybox 价格（可能过时，推荐用 csv[18]） | `[timestamp, price, timestamp, price, ...]` |
| 8 | Used 价格 | 二手价格 | `[timestamp, price, timestamp, price, ...]` |
| 9 | Used 跟卖数量 | 二手跟卖数量 | `[timestamp, count, timestamp, count, ...]` |
| 10 | NEW 跟卖数量 | 全新跟卖数量 | `[timestamp, count, timestamp, count, ...]` |
| 11 | 新品数量 | 全新品数量 | `[timestamp, count, timestamp, count, ...]` |
| 12 | 二手数量 | 二手品数量 | `[timestamp, count, timestamp, count, ...]` |
| 13 | **Amazon 自营数量** | Amazon 自营库存数量 | `[timestamp, count, timestamp, count, ...]` |
| 14 | **Amazon 自营 NEW 价格** | Amazon 自营全新价格（同 csv[0]） | `[timestamp, price, timestamp, price, ...]` |
| 15 | **Lightning Deal 价格** | Lightning Deal 价格 | `[timestamp, price, timestamp, price, ...]` |
| 16 | **Warehouse 价格** | Amazon Warehouse 价格 | `[timestamp, price, timestamp, price, ...]` |
| 17 | **List Price** | 建议零售价（List Price） | `[timestamp, price, timestamp, price, ...]` |
| **18** | **Buybox 卖家时序** | Buybox 持有者信息 | `[timestamp, price, sellerId, ...]` |
| 19 | **Used New 价格** | 二手新品价格 | `[timestamp, price, timestamp, price, ...]` |
| 20 | **Used Like New 价格** | 二手类新品价格 | `[timestamp, price, timestamp, price, ...]` |
| 21 | **Used Very Good 价格** | 二手非常好价格 | `[timestamp, price, timestamp, price, ...]` |
| 22 | **Used Good 价格** | 二手良好价格 | `[timestamp, price, timestamp, price, ...]` |
| 23 | **Used Acceptable 价格** | 二手可接受价格 | `[timestamp, price, timestamp, price, ...]` |
| 24 | **Collectible New 价格** | 收藏级新品价格 | `[timestamp, price, timestamp, price, ...]` |
| 25 | **Collectible Like New 价格** | 收藏级类新品价格 | `[timestamp, price, timestamp, price, ...]` |
| 26 | **Collectible Very Good 价格** | 收藏级非常好价格 | `[timestamp, price, timestamp, price, ...]` |
| 27 | **Collectible Good 价格** | 收藏级良好价格 | `[timestamp, price, timestamp, price, ...]` |
| 28 | **Collectible Acceptable 价格** | 收藏级可接受价格 | `[timestamp, price, timestamp, price, ...]` |
| 29 | **Refurbished 价格** | 翻新价格 | `[timestamp, price, timestamp, price, ...]` |
| 30 | **FBA Fees** | FBA 费用 | `[timestamp, fee, timestamp, fee, ...]` |
| 31 | **Amazon 自营（含税）** | Amazon 自营含税价格 | `[timestamp, price, timestamp, price, ...]` |
| 32 | **NEW 第三方（含税）** | 第三方含税价格 | `[timestamp, price, timestamp, price, ...]` |
| 33 | **Buybox（含税）** | Buybox 含税价格 | `[timestamp, price, timestamp, price, ...]` |
| 34 | **Used（含税）** | 二手含税价格 | `[timestamp, price, timestamp, price, ...]` |

**时序数据解析规则**：
- 格式为 `[timestamp1, value1, timestamp2, value2, ...]` 交替排列
- timestamp 是 Keepa 分钟时间戳，转换为 UTC 时间：`datetime.fromtimestamp(ts * 60 + 1293840000, tz=timezone.utc)`
- price 单位为**分**（cents），需除以 100 得到元
- price = -1 表示该时间点无数据（缺货/无报价）

### 1.5 Offer 对象字段

| 字段 | 类型 | 说明 |
|------|------|------|
| `sellerId` | string | 卖家 ID |
| `isAmazon` | bool | 是否 Amazon 自营 |
| `isFBA` | bool | 是否 FBA |
| `isPrime` | bool | 是否 Prime |
| `isScored` | bool | 是否有评分 |
| `score` | int | 卖家评分 |
| `condition` | int | 1=NEW, 2=UsedLikeNew, 3=UsedVeryGood, 4=UsedGood, 5=UsedAcceptable |
| `offerCSV` | array | 该 Offer 的价格时序 `[timestamp, price, timestamp, price, ...]` |
| `offerNote` | string | Offer 备注 |

### 1.6 常用取数场景

#### 场景 A：获取当前 Amazon 自营价
```python
csv[0] 的最后有效 price 值
```

#### 场景 B：获取第三方最低新品价（用于 MAP 检测）
```python
csv[1] 的最后有效 price 值
```

#### 场景 C：判断 Buybox 持有者
```python
csv[18] 的最后一条记录：
  - sellerId=0 → Amazon 持有 Buybox
  - sellerId≠0 → 第三方卖家持有 Buybox
  - price=-1   → Buybox 丢失（无有效报价）
```

#### 场景 D：获取所有 Offer 并找最低价
```python
遍历 offers[]，筛选 condition=1（NEW），排除 isAmazon=True，
从每个 offerCSV 中取最后有效 price，取最小值
```

#### 场景 E：判断 Listing 是否消失（数据新鲜度）
```python
csv[0] 的最后 timestamp → 转换为 UTC 时间
如果距今超过 5 小时无新数据点 → Listing 可能已下架
注意：product.lastUpdate 只是 Keepa 扫描时间，不能作为判断依据
```

#### 场景 F：获取 BSR 排名
```python
csv[6] 的最后有效 rank 值
```

#### 场景 G：获取销量估计
```python
csv[2] = 30天销量, csv[3] = 90天销量, csv[4] = 180天销量, csv[5] = 365天销量
取最后有效值
```

---

## 二、xlsx 推广表 & 基础信息表配置

### 2.1 文件格式

xlsx 文件需包含两个 Sheet：

**Sheet 1：推广表**

| ASIN | 开始时间 | 结束时间 | Deal price |
|------|----------|----------|------------|
| B0DJ71KZXF | 2026-01-01 | 2026-03-31 | 139.99 |
| B07N8N6C85 | 2026-02-01 | 2026-02-28 | 89.99 |

**Sheet 2：基础信息表**

| ASIN | 产品简称 | MSRP | MAP |
|------|----------|------|-----|
| B0DJ71KZXF | DE 空气炸锅 | 179.99 | 149.99 |
| B07N8N6C85 | DE 咖啡机 | 99.99 | 89.99 |

### 2.2 列名匹配规则

- 不区分大小写
- 支持部分匹配（如 "deal price" 可匹配 "Deal Price" 或 "deal_price"）
- 日期格式支持：`YYYY-MM-DD`、`YYYY/MM/DD`、`DD.MM.YYYY`、Excel 序列号
- 价格字段自动去除 `€`、`$` 前缀和逗号千分位

### 2.3 使用方式

```bash
# xlsx 文件放在项目根目录（Skill Station/alfred-v1/）
python -m monitoring.main --xlsx promotion_template.xlsx

# 也可以放在任意位置，使用绝对路径或相对路径
python -m monitoring.main --xlsx D:/推广表/2026年5月.xlsx
```

当指定 `--xlsx` 参数后：
- **价格合规检查**：优先使用 xlsx 数据
  - 推广期内 → 对比 Amazon 自营价 vs Deal price
  - 非推广期 → 对比 Amazon 自营价 vs MSRP
- **MAP 跟卖检测**：对比第三方最低新品价（csv[1]）vs MAP
  - 低于 MAP → CRITICAL 告警
  - 低于 MSRP 但高于 MAP → HIGH 告警

---

## 三、核心监控逻辑（AI Agent 执行参考）

### 3.1 价格合规检查

```
输入：ProductSnapshot（含 amazon_new_price）+ XlsxData（含推广表 + 基础信息表）

逻辑：
  1. 检查当前是否有生效推广（start_date <= today <= end_date）
  2. 有推广 → 对比 amazon_new_price vs deal_price
     - 当前价 > deal_price × 1.05 → 推广价未生效（MEDIUM）
     - 当前价 < deal_price × 0.95 → 价格异常低于推广价（HIGH）
  3. 无推广 → 对比 amazon_new_price vs MSRP
     - 当前价 > MSRP × 1.10 → 价格超出 MSRP（LOW）
     - 当前价 < MSRP × 0.90 → 价格异常低于 MSRP（MEDIUM）
```

### 3.2 MAP 跟卖检测

```
输入：ProductSnapshot（含 new_third_party_price_cents + lowest_new_offer_price_cents）
      + XlsxData（含 MAP + MSRP）

逻辑：
  1. 取 csv[1]（NEW 时序）最新价格 和 offers 中最低非 Amazon 新品价
  2. 取两者中更低的作为 actual_lowest
  3. 如果 actual_lowest < MAP → CRITICAL（MAP 违规）
  4. 如果 actual_lowest < MSRP 但 >= MAP → HIGH（低价跟卖）
```

### 3.3 Buybox 检测

```
输入：ProductSnapshot（含 buybox_winner_is_amazon + offers）

逻辑：
  1. 如果 buybox_winner_is_amazon == False → CRITICAL（Buybox 丢失）
  2. 遍历 offers，排除 Amazon 自营和 Buybox 持有者
  3. 如果 offer.price < amazon_new_price × (1 - undercut_pct) → HIGH（低价跟卖）
```

### 3.4 Listing 消失检测

```
输入：ProductSnapshot（含 last_data_ts + last_update_ts）

逻辑：
  1. 从 csv[0] 最后数据点时间计算 data_age_hours
  2. 如果 data_age_hours > max_data_age_hours（默认 5h）→ CRITICAL
  3. 注意：lastUpdate 只是 Keepa 扫描时间，不能作为判断依据
```

---

## 四、核心功能

### 4.1 数据采集
- **Keepa API**：价格、Buybox、库存、BSR、Offer 列表
- **SerpAPI**：Google 自然排名、购物广告、文字广告

### 4.2 告警规则
| 告警类型 | 说明 | 级别 |
|---------|------|------|
| 价格合规 | MSRP / MAP / 推广日历底价 | CRITICAL |
| MAP 违规 | 第三方最低价低于 MAP | CRITICAL |
| Buybox 丢失 | Buybox 被第三方夺走 | CRITICAL |
| Listing 消失 | 数据 5h 无更新（可能下架） | CRITICAL |
| 低价跟卖 | 第三方卖家低于 Amazon 定价 | HIGH |
| Title 变更 | 商品标题被修改 | MEDIUM |
| BP 变更 | Bullet Points 被修改 | MEDIUM |
| SEO 排名 | 关键词排名超出阈值或消失 | HIGH/MEDIUM |

### 4.3 去重引擎
- 同一问题在恢复前只告警一次
- 可配置重复提醒间隔（默认 24 小时）

---

## 五、使用方法

### 5.1 环境变量配置

```bash
KEEPA_API_KEY=your_keepa_key
SERPAPI_API_KEY=your_serpapi_key
FEISHU_WEBHOOK=your_feishu_webhook_url
```

### 5.2 命令行用法

```bash
# 检查全部 ASIN 与关键词
python -m monitoring.main

# 只检查指定 ASIN
python -m monitoring.main --asin B0DJ71KZXF

# 只运行 SEO 检查
python -m monitoring.main --keyword-only

# 只输出报告，不发飞书（调试用）
python -m monitoring.main --no-alert

# 更新指定 ASIN 的内容基线
python -m monitoring.main --update-baseline B0DJ71KZXF

# 使用 xlsx 推广表 + 基础信息表（文件放在项目根目录）
python -m monitoring.main --xlsx promotion_template.xlsx
```

### 5.3 自然语言触发

当用户提及以下内容时触发此技能：
- "执行全维度监控"
- "Alfred 检查一下"
- "价格合规告警"
- "Buybox 监控"
- "跟卖检测"
- "SEO 排名检查"
- "Listing 消失检测"
- "MAP 违规检测"
- "推广价格检查"

---

## 六、配置文件

### 6.1 products.yaml
产品监控配置，定义 ASIN、域名、SEO 关键词、告警渠道等。

```yaml
global:
  feishu_webhook: "${FEISHU_WEBHOOK}"
  alert_repeat_interval_hours: 24
  listing_disappear_rules:
    enabled: true
    max_data_age_hours: 5

products:
  - asin: "B0DJ71KZXF"
    name: "DE 示例产品"
    domain: "de"
    seo_keywords:
      - q: "heissluftfritteuse"
        engine: "google"
        gl: "de"
        target_organic_rank: 10
```

### 6.2 product_baselines.yaml
价格基准与推广日历（当未使用 --xlsx 时的 fallback）。

```yaml
baselines:
  - asin: "B0DJ71KZXF"
    msrp: 179.99
    floor_price: 139.99
    promotions:
      - name: "Current Promo"
        start_date: "2026-01-01"
        end_date: "2030-01-01"
        promo_price: 139.99
        min_price: 139.99
```

---

## 七、代码结构

```
scripts/monitoring/
├── main.py              # 主入口（支持 --xlsx 参数）
├── keepa_client.py      # Keepa API 封装（含 csv 时序解析）
├── serp_client.py       # SerpAPI 封装
├── alert_rules.py       # 告警规则引擎（含 xlsx 驱动检查）
├── xlsx_loader.py       # xlsx 文件读取模块（新增）
├── notifier.py          # 飞书推送
├── state_manager.py     # 状态管理
├── config/
│   ├── products.yaml
│   └── product_baselines.yaml
├── promotion_template.xlsx       # xlsx 模板（放在项目根目录，方便用户编辑）
└── state/               # 持久化状态
```

---

## 八、注意事项

- **禁止修改代码**：除非用户明确要求，否则保持代码原样
- **配置分离**：products.yaml 和 product_baselines.yaml 可独立更新
- **状态持久化**：告警状态、SEO 状态、内容基线存储在 state/ 目录
- **去重机制**：同一告警在重复间隔内不会重复发送
- **xlsx 优先**：指定 --xlsx 后，价格合规和 MAP 检测优先使用 xlsx 数据
- **Keepa 时间戳**：单位为分钟，epoch = 2011-01-01 00:00:00 UTC
- **价格单位**：Keepa 返回的价格单位为分（cents），需除以 100
