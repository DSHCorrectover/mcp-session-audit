# Opaque-Token Portability Triage v0.1（2026-12-20）

**母题**：Session-as-Identity antinomy（11-12 立桩）泛化为族谱——凡「provider 发给客户端持有的不透明令牌」，统一三问判定其是否背叛信任。

## 三问（任何 opaque token 的体检表）
| # | 问 | 判据 | 失守后果 |
|---|---|---|---|
| 1 | **Subject binding**：令牌绑没绑签发主体（user/api-key/account）？ | AD/字段含不可伪造的主体标识，回放时与已认证 caller 比对 | 跨用户互换（stolen-thoughts 攻击面 1） |
| 2 | **Context binding**：绑没绑上下文（session/会话位置/前驱链）？ | 哈希链/序数/Merkle，且编码结构化（PAE/长度前缀），变长字段禁裸拼接 | 跨会话/跨位置互换+链值碰撞（Eq.1 toy 实证 case/opacity-triage/） |
| 3 | **Replay binding**：同一令牌能否被消费两次？ | 服务端 replay-cache/序数强制（注意：与 stateless 目标的张力必须显式解决） | 无限重放、泄露放大 |

## 已知成员（族谱，持续收录）
- MCP Session-Id（2025-06-18 版）：三问全失守 → mcp-session-audit 57 端点雷达
- CoT thinking signature（Anthropic/OpenAI/Google）：三问全失守 → stolen-thoughts arXiv 2608.09867
- 待测：AP2 mandate / OAuth state / 支付 intent / ECR 恢复凭证（自家产品自我体检）

## 自我体检（吃自己的狗粮）
- CCS 收据：subject=signer 公钥指纹 ✓；context=nonce+family 挂载点 ✓；replay=收据流水号+验证器幂等 ✓ → 设计达标，待字段级正式审计
- ECR admission vector：绑定六维正交，A-structural 已档

## 使用纪律
- 本表=结构级检查（A-structural）；对真实系统的动态利用=A-poc，另走披露铁律
- 修复建议引用时：PAE/长度前缀/域分离 = 我方 RFC 8032 §8.8 与规范审读系列的方法论输出
