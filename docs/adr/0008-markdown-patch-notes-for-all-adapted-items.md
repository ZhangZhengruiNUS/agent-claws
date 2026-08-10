# 所有 Adapted Item 使用 Agent 可执行的 Markdown Patch Note

Skill 和 Plugin 的上游修改都只以 Markdown Patch Note 保存，即使修改对象是脚本或配置，也不维护独立补丁文件或修改副本。Patch Note 同时表达修改理念、具体目标、基准 commit、实施步骤和验证方式，使 Agent 能针对当前上游灵活实施；代价是结果不保证逐字节复现，因此 Agent 必须展示实际差异并在无法无歧义实施时请求用户决定。
