# Plugin 使用宿主原生安装机制

仓库把 Skill 作为主要的跨 Agent Portable Core；Plugin 虽可被收藏和通过自然语言请求安装，但不尝试统一 Claude Code、Codex 等宿主不同的包格式、hooks、MCP 或应用能力。Plugin 与 Skill 一样可以是原创、上游引用或上游加 Markdown Patch Note；其中 Original Plugin 保存完整内容，其他两类继续以上游为真源，实际安装均交给目标宿主的原生机制。原生机制必须消费已经固定并检查的同一本地 bundle、不可变 commit 或摘要锁定制品；若它会重新解析可变来源，或无法证明安装对象等价，Agent 必须披露检查降级并停止或再次取得用户明确确认。宿主必需的注册、缓存或 receipt 允许保留，但必须预先披露，且不得夹带 Agent Claws 的辅助文档或临时状态。
