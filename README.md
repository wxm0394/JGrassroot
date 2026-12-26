# Japanese Grassroot Core

日语互联网草根思潮长期跟踪研究的安全核心仓：Schema、确定性清洗/抽样/编码管线、
采集器插件接口、云图前端与方法论文档。

真实采集器实现、原始语料、Cookie/密钥、哨兵线索脚本永不进本仓（本地物理隔离），
两边只靠 Ingestion Contract（schema/ 下的 JSON Schema）耦合。
CI guardrail 会拦截 data/、*.db、cookies、collectors/local/ 等路径与密钥泄漏。

架构见 docs/ARCHITECTURE.md。
