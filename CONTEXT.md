# Agent Claws

Agent Claws 是一个面向个人长期维护的跨 Agent 能力收藏库。它统一描述可复用能力、来源和个人实践信息，同时保持各 Agent 宿主上的最终安装结果简洁、可运行。

## Language

**Item**:
仓库中可被发现、评估和安装的一个独立能力单元，可以是 Skill 或 Plugin。
_Avoid_: Claw、Toolbox Item、工具、资源

**Portable Core**:
不绑定某个 Agent 产品、能够被多个兼容宿主直接理解的能力正文与必要资源。
_Avoid_: 通用版、基础版

**Host Adapter**:
仅描述某个 Agent 宿主所需差异的薄适配说明；它帮助形成安装结果，但不属于最终安装内容。
_Avoid_: 专属 Skill、副本

**Design Compatibility**:
仓库内容在结构和表达上主动避免绑定单一 Agent，并允许安装 Agent 根据当前宿主完成必要的小幅调整；它不是逐产品测试或成功保证。
_Avoid_: 官方支持、认证兼容、已验证支持

**Item Entry**:
Item 在 `work/` 或 `life/` 用途分类中的统一目录，包含必需的 `README.md`，以及按来源和兼容需要出现的 `payload/`、`patches/` 或 `adapters/`。
_Avoid_: Catalog Entry、索引行、来源目录

**Item Name**:
Item 在本仓库中的全局唯一英文标识，用于目录定位、索引和自然语言安装请求。
_Avoid_: Runtime Name、显示标题

**Runtime Name**:
Skill 或 Plugin 安装后由目标宿主识别的名称；上游内容默认保留其既有 Runtime Name。
_Avoid_: Item Name、目录名

**Clean Installation**:
目标 Agent 中只保留所选能力运行所需内容的安装结果，不保留仓库副本、Host Adapter、安装回执或临时文件。
Plugin 宿主自身不可缺少的注册、缓存或状态不属于 Agent Claws 附加物，但必须在安装前披露并在结果中报告。
_Avoid_: 精简安装、最小安装

**Maintainer Comment**:
维护者以实际使用者身份，为某个 Item 偶尔写下的简短自由文本评论；它不等同于上游项目说明或客观兼容性声明。
_Avoid_: 体验文章、博客文章、官方介绍

**Upstream Reference**:
未在本仓库修改、由 Item Entry 指向原始开源项目的 Item。
Item `README.md` 的机器可读 `来源` 字段使用简写值 `Upstream`。
_Avoid_: 内置 Skill、镜像

**Original Item**:
由仓库维护者原创并在本仓库保存完整内容的 Item。
Item `README.md` 的机器可读 `来源` 字段使用简写值 `Original`。
_Avoid_: 自制版

**Adapted Item**:
以上游项目为内容真源，并在本仓库提供一个或多个可选 Patch Note 的 Skill 或 Plugin；本仓库不保存其完整修改副本。
Item `README.md` 的机器可读 `来源` 字段使用简写值 `Adapted`。
_Avoid_: 魔改版、复制版、内置修改版

**Patch Note**:
针对 Adapted Item 的 Agent 可执行 Markdown 修改说明，记录补丁理念、目标文件、基准上游提交、具体修改点、适用性判断、实施方法和验证方式。
_Avoid_: 分叉仓库、完整副本、独立补丁文件、宿主适配指南
