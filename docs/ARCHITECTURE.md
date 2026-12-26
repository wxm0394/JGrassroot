# 日语草根思潮：系统架构（2026-12-26 定版）

## 技术选型
- 主力语言 Python 3.12（后端 + 数据 + 采集 + LLM 管线）。
- 展示层 TypeScript + React + Vite（或纯静态导出）；云图 deck.gl / PixiJS（WebGL 点层）
  + ECharts（时间序列）。
- 存储：单机起步 SQLite（任务队列/审核状态/原始元数据）+ DuckDB/Parquet（评论与向量分析）；
  量级或并发逼到再迁 PostgreSQL + pgvector。不上 Redis / Kafka / Elasticsearch。
- 日语预处理：SudachiPy 分词词形还原 + fastText/langdetect 语言过滤
  + simhash/MinHash 清コピペ与定型文。
- 部署：本地 Linux / 私有 VPS，Docker Compose 三容器 collector / worker / web。

## 爬虫与主系统耦合：双表契约 + 插件注册
- 统一 Raw Schema：所有采集器（YouTube、増田/はてブ RSS、5ch 存档导入、哨兵）
  只写 `raw_items`（source, external_id, thread_id, parent_id, published_at,
  fetched_at, text_raw, meta_json, cohort_type, batch_id），保留层级与批次。
- 任务队列：`jobs` 状态机 pending → cleaned → sampled → encoded → reviewed → published；
  采集器完成批次即插入 jobs，worker 轮询消费。换源只换 collector 插件，下游零改动。
- 哨兵隔离：FB/IG 日文区日报等不可复现线索只写 `sentinel_leads`，
  给下一轮抽样提供候选词，绝不混入 raw_items 统计分母。

## LLM 分工（不干全活）
1. 规则先筛：语言/长度/去重/コピペ 全确定性代码，省 70%+ 无效 token。
2. 分层编码 Structured Output：只给抽样样本，强制 JSON Schema：
   topic、stance（批判/辩护/消极接受/中立）、attribution（自我/企业/制度/世代/外国人/家庭…）、
   action_intent（吐槽/求助/逃避/动员）、sarcasm_flag（疑似反串/语境不足，不硬判）、
   evidence_span（引用原句）。
3. 小模型批跑全量初标 + 强模型复核高不确定/疑似反串 + 人工盲标 200–300 条金标集
   （算混淆矩阵、κ、版本漂移）。
4. 聚类与理论提炼人机协同：multilingual-e5 / bge-m3 嵌入 + HDBSCAN 先算簇，
   LLM 只起网民原话式草稿名、写「三个研究发现」初稿；命名、发布结论、原文链接由人拍板。

## 代码与数据隔离（GitHub 安全核心仓 vs 本地）
上 GitHub：schema/（统一 Schema + 版本化 codebook YAML）、pipeline/（确定性清洗、
分层抽样、IPW 权重、LLM 结构化编码、金标评测、聚类导出）、
collectors/interface.py + collectors/mock/（抽象接口 + 合成数据）、
web/（云图/时间滑杆/理论卡/材料馆，只读聚合产物）、docs/ + tests/（契约测试、黄金回归）。
永不上 GitHub：真实采集器实现（反爬/会话/Cookie/代理）、原始语料与备份、
环境变量与 API Keys、哨兵抓取脚本、风控日志与本地调度。
护栏：本地采集器不在同一 git 树（entry point / COLLECTOR_MODULE_PATH 挂载）；
CI 加 gitleaks + 路径黑名单检查，防 Agent 误提交 cookies/data/raw/抓取脚本。
两边只靠 Ingestion Contract（JSONL / Parquet Schema）耦合。

## 与现状的映射（2026-12-26）
- 已有：本地采集器 crawler/（yt-dlp，46 频道注册表，pilot 245 支/22,052 条已落 SQLite）、
  确定性预筛、点赞分层编码队列、开放编码 500 条样本 + LLM 草案进行中。
- 待迁移：comments 表 → raw_items 契约（补 cohort_type/batch_id/thread_id）、
  jobs 状态机、sentinel_leads 表、SudachiPy/simhash 清洗、IPW 权重、
  编码 Schema 补 action_intent/evidence_span、嵌入聚类、web 云图。
- 迁移原则：pilot 数据不重抓，写一次性 ETL 把现有 SQLite 映射进 raw_items。
