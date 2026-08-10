# 使用自然语言实现零前置的 Clean Installation

最终用户无需预先安装 Agent Claws installer Skill 或专用 CLI，而是让当前 Agent 读取仓库根指令、定位所选 Item 并安装。该选择牺牲了专用安装器的一部分确定性，换取跨机器和跨 Agent 的最低使用门槛；安装协议因此必须要求宿主验证结果并清理 Item Entry 说明、Patch Note、Host Adapter、仓库副本和临时文件。
