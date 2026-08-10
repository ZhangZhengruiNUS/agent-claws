# Portable Core 作为真源，宿主差异使用薄适配层

仓库以跨 Agent 的 Portable Core 作为能力正文的唯一真源，只在某个宿主无法直接使用时增加 Host Adapter。这样可以避免为 Claude Code、Codex 等产品维护会逐渐漂移的完整副本，同时承认各产品在元数据、安装位置和工具权限上的真实差异；适配说明参与安装，但不进入最终能力目录。
