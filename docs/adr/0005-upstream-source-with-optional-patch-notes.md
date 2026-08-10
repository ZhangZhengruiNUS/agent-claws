# Adapted Item 使用上游真源和可选 Patch Note

修改过的开源 Skill 或 Plugin 不在本仓库保存完整副本，而是继续以上游仓库为内容真源，并保存带基准 commit 的可选 Markdown Patch Note。无论修改目标是说明、配置还是脚本，都由 Patch Note 表达理念、修改点、实施和验证方式，不维护独立差异产物。该方案降低长期同步成本并发挥 Agent 针对当前上游实施意图的能力，但无法安全或无歧义实施时必须停止并询问。
