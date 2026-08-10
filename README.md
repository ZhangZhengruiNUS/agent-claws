# Agent Claws

> Portable claws for every agent.

Agent Claws 是我长期维护的个人 Agent 能力收藏：包括日常使用的 Skills、Plugins、针对上游的 Markdown Patch Notes，以及少量跨宿主适配说明。它优先采用 Agent 原生、跨产品可理解的结构，面向 Codex、Claude Code、OpenClaw 及其他支持 Agent Skills 或能够读取仓库说明的 Agent。

`claws` 借用了“龙虾 Agent”的趣味联想，也表示 Agent 用来完成工作的可装备能力。Agent Claws 是独立的跨 Agent 项目，不隶属于 OpenClaw，也不限定于某个 Agent 产品。

## 核心理念

- **属于自己的才是最好的**：每个人的工作方式、风险偏好和使用习惯都不同。比起复制一份越来越大的公共清单，我更鼓励你参考本仓库的结构，建设自己的 Agent 能力仓库。
- **上游优先**：未修改的开源内容只记录来源，由安装 Agent 获取当前上游版本，避免仓库保存过时副本。
- **修改即说明**：对上游的个性化修改用 Markdown Patch Note 表达理念、修改点和验证方法，由 Agent 针对当前版本实施。
- **可移植优先**：Skill 的核心正文不依赖某个宿主的工具名、路径、专属命令或私有格式。宿主差异只在确有必要时放入薄适配层。
- **每句话都必须有用**：写入 `SKILL.md` 前先问：删除这句话后，触发、执行或验证是否仍能正确完成？如果答案是“能”，就删除。不要解释模型已经知道的常识，也不要为假设中的未来需求设计结构。
- **Agent 原生**：不要求预先安装专用 installer 或 CLI。把仓库地址和 Item Name 告诉当前 Agent，即可让它读取协议并完成安装。
- **干净安装**：最终目标目录只保留 Skill/Plugin 运行必需内容，不复制 Item README、Patch Note、Host Adapter、安装回执或仓库副本。

## 欢迎推荐，但收录由我决定

欢迎通过 [Issue](../../issues) 或 Pull Request 推荐你认为值得使用的 Skill/Plugin，也欢迎修复失效链接、补充许可证信息、改进 Patch Note 或 Host Adapter。

这是一个个人工具仓，而不是追求收录数量的公共大全。候选内容是否合入，会由我实际了解或验证后再决定；项目热度、PR 完整度或 stars 数量都不会自动转化为收录资格。“我的评论”也只代表我自己的使用体验。

如果这套方案对你有帮助，更推荐直接复用结构建立自己的 Agent tool repository：保留你真正使用的内容，并通过 Patch Note 把开源 Skill/Plugin 加工成适合自己习惯的版本。

参见 [贡献指南](./CONTRIBUTING.md)。

## 无需预装：直接让 Agent 安装

把下面这段话交给 Claude Code、Codex 或其他能够读取 GitHub 仓库的 Agent：

```text
请从 https://github.com/<owner>/agent-claws 安装 <item-name>。
先读取仓库根目录中适用于当前 Agent 的指令；安装前让我选择用户级或项目级，
并让我选择是否执行标准安全检查。最终只保留运行所需内容并验证安装结果。
```

一次安装多个 Item 时，可以直接列出名称。未指定作用域或安全检查偏好时，Agent 会在同一次确认中询问。

> 根指令文件只有在仓库已被 Agent 打开或取得后才会自动发现。因此远程安装请求中应明确要求“先读取仓库根目录指令”。

## Item 模型

Skill 和 Plugin 都可以采用以下三种来源形态：

| 来源 | 仓库保存什么 | 安装时怎么做 |
| --- | --- | --- |
| `Original` | `payload/<item-name>/` 中的完整内容 | 只复制 payload |
| `Upstream` | 上游链接、路径和许可证 | 临时获取当前上游内容 |
| `Adapted` | 上游信息和可选 Markdown Patch Notes | 获取上游，判断补丁是否仍适用，再由用户选择 |

三种来源使用完全相同的 Item Entry。来源只决定 payload 从哪里取得，不改变分类位置和浏览方式。

Plugin 仍使用目标宿主的原生安装机制，并必须声明目标宿主；Agent Claws 不把一个宿主的 Plugin 格式转换成另一个宿主的格式。

## 仓库结构

```text
agent-claws/
├─ README.md
├─ AGENTS.md
├─ CLAUDE.md
├─ GEMINI.md
├─ CONTEXT.md
├─ work/
│  └─ <optional-subcategory>/
│     └─ <item-name>/
│        ├─ README.md
│        ├─ payload/       # Original Item 才存在
│        ├─ patches/       # Adapted Item 按需存在
│        └─ adapters/      # 确有宿主差异时存在
├─ life/
│  └─ ...
├─ docs/
│  ├─ templates/
│  ├─ requirements.md
│  ├─ adr/
│  └─ research/
└─ scripts/
```

- 一级分类目前只有 `work/` 和 `life/`，第二级分类按需创建。
- 每个 Item 只属于一个分类，不使用标签，也不在不同目录重复保存。
- Item Name 在整个仓库中全局唯一。
- 所有 Item 都从自己的 `README.md` 进入；它可以包含一段可选的“我的评论”。
- 新增、移动、重命名或删除 Item 时，必须同步本页索引。

## 收藏索引

### Work

#### Planning

- [Decision Forge](./work/planning/decision-forge/)

## 安全与权限

安装前安全检查由用户选择：

- **跳过检查**：适合用户自己信任的来源；安装报告仍会显示来源、commit、目标路径和能力概况。
- **标准检查**：本地、只读地检查目标 payload，不执行脚本、不启动 MCP、不安装依赖、不上传源码。
- **深度检查**：只有用户主动要求或标准检查发现复杂风险时才提出；任何联网、内容外发或动态执行都必须另行确认。

标准检查针对 Patch Note／Host Adapter 已处理后的最终暂存内容；检查后内容若再次变化，需要重新检查。扫描无发现不代表安全认证。高风险发现不会自动安装，必须展示证据并再次取得用户确认；宿主平台拒绝的操作不能绕过。

无论用户是否跳过可选检查，Agent 都必须固定实际来源 commit、阻止路径越界、检查目标冲突并安全提交最终结果。这些是安装完整性边界，不被“跳过检查”关闭。

详细设计见 [需求文档](./docs/requirements.md) 和 [架构决策记录](./docs/adr/)。

## License

仓库原创内容和通常的社区贡献采用 [MIT License](./LICENSE)。仅被引用或通过 Patch Note 调整的上游内容继续遵循各自许可证；根许可证不会重新授权上游项目。
