# Stateless Identity Antinomy v2 — 2026-07-28 规范下的身份归属缺口

> 版本：v2.0（2026-12-16）。前身：Session-as-Identity antinomy（2025-06-18 版，见 THREAT-MODEL.md/SBSR.md——历史记录保留不删，文末演进注）。
> 依据：官方规范 2026-07-28 + 发布公告（blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate，逐行摘录核对）。SEP 编号锚齐。

## 一、规范变化（官方原文锚）

- `initialize`/`initialized` 握手移除（SEP-2575）：protocol version / client info / capabilities 改为**每请求经 `_meta` 传输**
- `Mcp-Session-Id` 与协议级会话移除（SEP-2567）：「any MCP request can land on any server instance」
- 应用状态改 explicit-handle：「mint an explicit handle (a `basket_id`, a `browser_id`) … have the model pass it back as an ordinary argument」
- `Mcp-Method`/`Mcp-Name` header 强制（SEP-2243）
- Tasks 扩展：server-directed 生命周期，**`tasks/list` 被移除，官方理由原文「because it can't be scoped safely without sessions」**

## 二、v2 论点：协议会话没了，身份问题更尖锐

**Antinomy（三环）：**

1. **身份 = 自报，零验证**：clientInfo 从握手时的一次性声明变成每请求 `_meta` 自报。任何请求可来自任何实例、自称任何 client——协议层没有任何机制验证「这个请求是谁发的」。SEP-2243 只让服务端校验 header 与 body **一致性**，不校验**真实性**。
2. **状态 = 模型线程传递的 handle，零授权绑定**：官方把状态管理显式交给模型（basket_id 在工具间传递）。handle 被截获/猜中/跨会话重放 = 权限被接管；模型不可辨别一个 handle 是否属于「当前被授权的那个用户」。官方原文承认这模式让模型可以「hand them off between steps」——对正当用户是特性，对攻击者是通道。**规范级锚（Security Best Practices, 2026-07-28）**：官方设立「State Handle Hijacking」节并原文规定「MCP servers MUST NOT treat possession of a state handle as authentication」——持有≠授权从论点升格为规范要求；但该缓解只有 server 侧可做（`<user_id>:<handle>` 键控），第三方不可验证——独立判定层空位的官方自证。
3. **官方亲口承认 scoping 缺口**：`tasks/list` 移除理由原文=「无会话无法安全 scoping」。即官方在 Tasks 域承认：没有会话，就没有安全的范围界定。但同样的无会话条件适用于**所有**工具调用——scoping 问题是协议层的，不是 Tasks 特有的。

## 三、对位：动作级签名收据补双缺口

- 收据三要素 = client 身份（可验证非自报）+ 动作内容 + 授权绑定（该动作被哪个授权批准）——正好补 §二 的 1+2 两洞
- 对 §二.3：CCS 五分类判定 + ASSERTION-GRADES 提供「无会话时代的 scoping 判定」方法论
- 引用纪律：draft-correctover-ccs rev12，individual submission, not an RFC or IETF endorsement

## 四、与 v1 论点的关系

v1（Session-as-Identity）：2025-06-18/2025-11-25 版 `Mcp-Session-Id` 无主体绑定 → P-SL1 零握手 / P-A1 认证后跨主体接管。
v2 不是推翻 v1，是**对位升级**：v1 的批判对象（协议会话）被官方移除；v1 的深层论点——「传输层标识 ≠ 动作主体身份」——在 stateless 下以更尖锐形态成立（自报 _meta + 零绑定 handle）。P-SL1/P-A1 向量定义按 2026-07-28 形态重写（重写件→census-v2-VECTORS.md 增补）。

## 五、引用锚清单（全部 2026-12-16 实证）

- 官方公告原文（本文件 §一 各引句）
- 规范正式页 modelcontextprotocol.io/specification/2026-07-28
- 旧论点记录：THREAT-MODEL.md / SBSR.md / SEP-COMMENT-SBSR.md（保留）
- 明确不做：不宣称官方「承认漏洞」——官方承认的是 scoping 在无会话下的技术困难（`tasks/list` 设计取舍），非安全缺陷定性；对外措辞用「官方原文承认无会话下无法安全 scoping」，禁升格为「官方承认协议不安全」
