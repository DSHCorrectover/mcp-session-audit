# 普查判定向量矩阵 v2（2026-11-24，主人令「向量要足够精确」）
每向量 = 字段级锚 + MAY/MUST 语义分级 + achieved 判据。禁止 over-claim：MAY 级缺口标「exposure」不标「violation」。
## 锚文本源
- MCP spec 2025-06-18：§Sessions（Mcp-Session-Id header）、§Authorization（OAuth 2.1 resource server）、§Transports（streamable HTTP）
- RFC 9728（protected resource metadata）、RFC 6750（bearer）
## 向量
| ID | 判定 | 精确判据（字段级） | 语义等级 | 锚 |
|---|---|---|---|---|
| V1 | anonymous-init-accepted | POST initialize → HTTP 200 且 res.result.serverInfo 存在 且无 WWW-Authenticate 挑战史 | exposure（若 spec 仅推荐 auth）/ MUST violation（若 fit authorization 节口径） | MCP §Authorization; spec 明文 servers SHOULD use OAuth 2.1 |
| V2 | no-session-binding | 200 响应且响应头无 Mcp-Session-Id | **exposure**（spec 用 MAY assign）——不得标 violation | MCP §Sessions: "MAY assign a session" |
| V3 | foreign-session-accepted | 请求头 Mcp-Session-Id=<伪造未协商值> → 非 400/404 且继续处理 | **violation**（spec MUST validate session id） | MCP §Sessions: "MUST reject...400/404" |
| V4 | auth-metadata-posed | 401 且 WWW-Authenticate 含 resource_metadata 指向 RFC 9728 文档 | 正面判定（properly configured） | RFC 9728 §5 |
| V5 | tools-listed-anon | initialize 后 tools/list 无鉴权返回且工具名匹配资金指纹（transfer/swap/pay…census 词表） | exposure（耦合 census 资金指纹） | census 13,054 词表 |
| V6 | plaintext-transport | 端点 URL scheme=http:// | violation（MCP 要求 HTTPS per transport 节口径） | MCP §Transports |
## 方法学（可审计）
- 每端点每向量 ≤1 次良性请求；零注入、零状态变更；V3 使用伪造格式 session id（不重放他人真实会话）
- achieved 判据：重放脚本 exit 0 + 字段值逐字在 evidence JSON
- 11-18 v0.1 方法论沿用并升级（95 候选→registry 全量）
