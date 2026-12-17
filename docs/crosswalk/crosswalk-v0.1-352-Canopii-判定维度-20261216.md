# Crosswalk v0.1 — T/TAF 352 七域 × Canopii 六域 × Correctover 判定向量

> 版本：v0.1 草（定稿 due 2026-12-20，硬截止 12-29）
> 基线：MCP 规范 **2026-07-28**（终版已发布；SEP 编号锚齐，见 reports/普查对齐-2026-07-28规范基线升级方案.md）
> 骨架来源：①T/TAF 352-2026《MCP Server 安全技术要求》七域（电信终端产业协会 2026-06-17 实施——**诚实边界：全文付费未逐页，本表域标题取公开著录级，对接泰尔实验室前以正式文本核对**）②Canopii MCP Security Index 六域控制目录（rubric v2.11.0，CC BY 4.0，capturedAt 2026-12-14，我方留档 reports/mcp-security-index/）
> 映射对象：Correctover 判定维度（五分类 schema + 恢复准入六维 + census 暴露面字段）

---

## 一、三列映射总表

| # | T/TAF 352 七域 | Canopii 六域 | Correctover 判定维度与证据锚 |
|---|---|---|---|
| 1 | 访问控制 | transport & auth；secrets（部分） | **授权完整性判定**（229,827 判定向量组，固定向量+幂等重放，probityai/agent-evidence-vectors）；**census 零鉴权口径**（42,163 实测，T0 DOI 10.5281/zenodo.24496532，登记号 202611240000004）；Canopii 57% 无鉴权做第三方互证（CC BY 4.0 引用注 Attribution）。2026-07-28 注：SEP-2468 iss 校验 / SEP-2352 凭证绑定 issuer=授权域新判据 |
| 2 | 通信与接口 | transport & auth | **census 传输形态分布**（stdio/HTTP 端点级实测）；SEP-2243 `Mcp-Method`/`Mcp-Name` header 合规（header 与 body 不一致须拒）；SEP-2567 会话移除后端点兼容性判定（stateless 接口面重扫=T1 批次新字段）；错误码口径 SEP-2164（-32002→-32602） |
| 3 | 工具与资源 | tool integrity；code safety | **name-collision / preference manipulation / 元数据注入真实实例**（census 八批次）；tool poisoning markers（Canopii 4% 作对照分布）；参数正当性判定（向量组）；schema 校验口径 SEP-2106（JSON Schema 2020-12，禁外部 $ref 自动解引用） |
| 4 | 执行环境 | code safety | **恢复准入判定**（ECR 六维正交 288 向量，PyPI 0.1.3/npm 0.1.1 双发，CROSSWALK-ECR-RA.md 在案）；故障恢复与鲁棒性=352 表 10 关注点对位 |
| 5 | 供应链与更新 | dependencies；maintenance | **typosquatting/supply 面**（census registry 域名/包名冲突维度）；registry 漂移追踪（八批次时序）；Canopii maintenance 域做对照 |
| 6 | 数据安全与隐私保护 | secrets | **secrets 暴露实测**（census 扫描维度：sk_live_/连接串等——npm 3.5.0 抓修先例在案）；数据集自身=周更活性+政府存证 |
| 7 | 日志审计与安全监控 | maintenance（部分） | **CCS 动作级签名收据**（draft-correctover-ccs rev12，individual submission not an RFC or IETF endorsement）；五分类 schema + ASSERTION-GRADES（A-structural/A-dynamic/A-poc）；审计留痕=收据证据链 |

## 二、判定口径边界（对外引用必带）

1. **verified-only 原则**：我方数字=逐字节实测+SHA-256 冻结；Canopii 95,616 servers 中 liveProbed 仅 2,853（3%）——其 32% D/F 含「未验证到」成分（confidence Low 19,667 台 D/F 100%）。crosswalk 中两者并排时必须带此口径注，禁混用计分。
2. **Canopii 数据 CC BY 4.0**：引用其六域目录与 headline 数字须 Attribution（MCP Security Index, Canopii, rubric v2.11.0, CC BY 4.0）；我方对其做 crosswalk=把它变成上游输入而非竞品。
3. **352 诚实边界**：域标题=公开著录级；全文核对是对接泰尔实验室的前置动作（对接时补正式文本逐域核对，差异项记录）。
4. **数字口径白名单**：42,163（census）/ 229,827（判定向量）/ 288（ECR）——SHA-256 并肩；禁 10.6 万行等非凭证口径。
5. **规范基线**：所有 SEP/协议行为判据按 2026-07-28；2025-11-25 及更旧基线的判定结果标注基线版本，不做跨版本混算。

## 三、2026-07-28 新增维度（T1 批次入采集器）

| 维度 | SEP 锚 | 对应域 |
|---|---|---|
| 协议版本分布（2026-07-28 vs 2025-11-25 vs 更旧） | SEP-2575/2567 | 通信与接口 |
| `Mcp-Method`/`Mcp-Name` header 合规率 | SEP-2243 | 通信与接口 |
| `server/discover` 支持率 | SEP-2575 | 通信与接口 |
| Tasks/MCP Apps 扩展采用率 | SEP-2133/1865 | 工具与资源 |
| 授权六 SEP 合规基线（iss 供应率等） | SEP-2468/837/2352/2207/2350/2351 | 访问控制 |

## 四、实例锚（2026-12-16 全部 API 实证，36c 类幻想锚零容忍）

**两仓分工（12-16 API 实证 + AGENTS.md L358 权威钉）**：
- `DSHCorrectover/verifier-divergence-corpus` = 跨实现分歧测量 corpus（DOI 10.5281/zenodo.24618874）：vectors.json 10 向量（**现行锁 82d15c0a0c58…f726e52a** @ 定义性提交 2704e430；历史锁 0c517462…a04 **作废禁引**）；11-28 打包快照 @ de36cfd76012e243；payment 向量子集 @ ef96844454a01ea9；third-party receipts @ de36cfd7
- `probityai/agent-evidence-vectors` = conformance suite 向量仓（vectors/ accept 组+MANIFEST+CONSUMERS，API 实证在案；论文红线钉组 250de755/b15c0c70/c6133d7c ✓ 可达）

| 域 | 最小可重放锚 |
|---|---|
| 访问控制 | verifier-divergence-corpus vectors.json（锁 82d15c0a）10 分歧向量幂等重放；census 零鉴权字段 T0 DOI 24496532 |
| 通信与接口 | probe 已验证通道 reproduce.py（mcp-session-audit/audits/，快照优先 --live 显式） |
| 工具与资源 | census name-collision/preference manipulation 实例字段（T0 DOI 24496532 八批次） |
| 执行环境 | ECR 288 向量六维正交（recovery-admission/，PyPI 0.1.3 实装） |
| 供应链与更新 | census typosquatting/registry 漂移时序（八批次 SHA-256 冻结） |
| 数据安全与隐私 | census secrets 维度（npm 3.5.0 抓修先例 record） |
| 日志审计 | CCS 收据链 draft-correctover-ccs rev12 + ASSERTION-GRADES.md（session-audit 仓） |
| （ext-apps 对位）| — | apps-divergence-vectors-v0.1（6 条 A-structural，TV-A6=官方「auditable」无格式定义的证据层空位锚，DOI 锚同 corpus 仓） |

**引用纪律**：229,827 总量口径挂登记号 202611240000004（政府存证）；公开可核部分=上表子集，逐字标注子集范围，禁把全量当公开仓内容引用。

## 五、待定稿项（→12-20）

- [ ] 352 全文取得后逐域核对域标题级映射（付费下载或泰尔对接渠道）
- [x] 每域最小可重放实例锚（12-16 已补齐，全部 API 实证）
- [ ] 英文版（ext-* conformance 供给与国际线共用骨架）
- [ ] SEP-2484 conformance suite 格式对齐（Final 前置新规）

## 来源清单
- reports/普查对齐-2026-07-28规范基线升级方案.md（SEP 全锚）
- reports/mcp-security-index/判读-20261215.md + data-202612.json（CC BY 4.0 留档）
- reports/阅读笔记/T-TAF352-2026-MCP服务器安全技术要求.md（著录级）
- gtm/公开事实卡-对外话术唯一权威源.md（数字白名单与引用纪律）

## 六、MCP-UPD（Parasitic Toolchain）映射节（2026-12-17 并入）

> 来源：IEEE S&P 2026《Parasites in the Toolchain》（arXiv 2509.06572，上交大+HKUST+长亭；引用=事实性学术引用，非背书）。其攻击三阶段逐项映射到我方判定维度——攻方论文=我方行为链判定类目的第三方需求证明。

| MCP-UPD 阶段 | 攻击动作 | 对应 352/Canopii 域 | Correctover 判定锚 |
|---|---|---|---|
| ① Parasitic Ingestion | 外部数据源恶意指令经正常 get_posts 进入上下文 | 工具与资源 / 数据安全 | tool poisoning markers（census 实例字段）；参数正当性判定（向量组）；规范面 SEP-2106 schema 校验 |
| ② Privacy Collection | 正常 read_file 读 mcp.json/隐私 | 访问控制 / secrets | census 零鉴权字段（T0 DOI 24496532）；least-privilege 缺失=其根因结论，我方 229,827 向量做供给侧实证 |
| ③ Privacy Disclosure | 正常 send_mail 外传 | 日志审计 | **CCS 动作级签名收据**（rev12）——出站动作留痕正是该论文缺口的解法；跨工具行为链判定=我方类目扩展候选（corpus 扩展，v0.2 议题） |

判读边界：MCP-UPD=攻击路径分类（injection chain 学），我方=授权一致性判定（verdict 学）——互补非撞车；其 S&P 录用=赛道地位第三方背书（对外话术可事实性引用「S&P 2026 论文证实 MCP 缺 least-privilege 与 context-tool isolation」）。
