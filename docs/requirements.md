# Agent Claws 需求

本文档记录 Agent Claws V1 已确认的需求，作为当前实现和后续维护的设计基线。新增或改变这些约定时，应通过文档和 ADR 记录决定。

## 目标

- 建立一个名为 `agent-claws` 的开源 GitHub 仓库，作为维护者个人常用 Agent Skills、Plugins 与相关实践信息的长期收藏。
- 优先采用跨 Agent、Agent 原生的表达方式，服务 Claude Code、ChatGPT/Codex 及其他主流 Agent 产品。
- 用户在不同机器和 Agent 产品中，能够通过一段简单自然语言选择并安装一个或多个能力。
- 安装后的目标目录保持干净，只包含所选能力实际运行所需内容。

## 已确认需求

### 内容来源与保存方式

- Skill 和 Plugin 都适用 Original Item、Upstream Reference、Adapted Item 三种来源形态。
- 三种来源形态在用途分类中的放置位置、Item Entry 结构和 Agent 发现流程一视同仁；来源形态只决定安装时从哪里取得 payload，以及是否存在可选 Patch Note。
- Agent 总是先读取 Item 目录中的 `README.md`，再按其中的来源声明解析 Original、Upstream Reference 或 Adapted Item。
- 未修改的社区开源 Skill 或 Plugin 使用 Upstream Reference：目录保存链接、来源和必要的版本信息，不复制完整内容。
- Upstream Reference 默认让安装 Agent 获取条目所指向的当前上游内容，并在当次安装报告中记录实际 commit；因此无需在本仓库维护上游副本，也不会把“最新版”当成不可追溯的版本描述。
- 原创 Skill 或 Plugin 作为 Original Item 在仓库中保存完整内容。
- Adapted Item 仍以上游仓库为内容真源；本仓库只保存上游链接和可选 Patch Note，不保存完整修改副本。
- 每个 Patch Note 必须记录上游地址、目标 Skill／Plugin 路径、创建或更新补丁时对应的上游 commit、补丁目的、修改内容、适用性判断和应用方法。
- Patch Note 的基准 commit 必须使用完整、不可变的 Git commit SHA，不能使用分支名、移动标签或缩写 SHA。
- Patch Note 的规范化上游 URL 必须与 Item 上游一致；安装 Agent 必须确认基准 commit 确实存在于该仓库，并判断其与当前固定 tree 的关系。无法建立来源时停止，不得声称补丁基础可追溯。
- 无论修改目标是 Markdown、配置还是脚本，修改都以 Markdown Patch Note 表达；不保存独立 `.patch`、修改后的脚本副本或其他差异产物。
- Patch Note 可以在正文中使用代码块、前后片段或 unified diff 帮助 Agent 精确理解，但这些仍属于同一个 Markdown 说明文件。
- 安装 Agent 根据当前上游实施 Patch Note，必须展示实际改动并执行说明中定义的静态验证；动态验证只有在用户另行授权且具备合格隔离环境时才执行，否则明确报告未完成。无法无歧义实施时停止并询问用户。
- Patch Note 使用 `active`、`upstreamed` 或 `obsolete` 表示当前维护状态。
- 产品专属实现是例外。Portable Core 应是默认，只有宿主差异无法避免时才增加 Host Adapter。

### Skill 与 Plugin 边界

- Skill 是第一版主要的跨 Agent 可移植和可安装对象，优先采用 Portable Core。
- Plugin 可以作为 Item Entry 被发现、评价和通过自然语言请求安装，但实际安装必须使用当前目标宿主的原生机制。
- Plugin 原生机制必须消费已经解析和检查的同一本地 bundle、不可变 commit 或摘要锁定制品；如果原生机制会重新解析可变来源，或无法证明实际安装对象与检查对象一致，Agent 必须停止或取得用户对检查降级的再次明确确认。
- 调用 Plugin 原生机制前，必须展示实际 scope、目标路径、命令、hooks、依赖、联网行为和宿主将保留的必要状态。
- 仓库不尝试把某个宿主的 Plugin 自动转换为另一个宿主的 Plugin，也不定义统一的跨平台 Plugin 包格式。
- Upstream Reference Plugin 只保存上游链接和说明；Adapted Plugin 在此基础上保存可选 Markdown Patch Note；Original Plugin 保存完整内容。
- 所有 Plugin Item 都必须明确标注目标宿主；同一个上游包确实支持多个宿主时可以列出多个。宿主属性不改变其原创、上游引用或上游加修改三种来源形态。
- 第一版不建设跨宿主 Plugin adapter 生成系统。

### 分类

- 第一版一级分类只包含 `work/` 和 `life/`。
- 不预设 `agent/`、`misc/` 或 `other/`；只有真实 Item 无法归入现有分类时才新增一级分类。
- 分类目录最多两层，不计算具体 Item 的目录名称。
- 第二层分类按需创建；一级分类内容较少时，可以直接放置 Item，不强制建立第二层。
- 每个 Item 只属于一个分类目录，不在多个分类中重复保存或建立镜像条目。
- 不引入标签系统；查找主要依靠分类目录、名称和文本搜索。
- 目录名、Item 标识和机器读取字段使用英文小写连字符形式。
- `README.md` 中的标题、简介和 Maintainer Comment 可以使用中文。
- 不维护中英文两套平行目录。
- `<item-name>` 在整个仓库中全局唯一，不只是在当前分类目录内唯一。
- Item 移动到其他用途分类时保持名称不变；发生名称冲突时使用更明确的英文小写连字符名称。

### 跨 Agent 指令入口

- `AGENTS.md` 是仓库级安装协议和维护约定的唯一完整正文。
- `CLAUDE.md` 仅通过 `@AGENTS.md` 导入公共正文。
- `GEMINI.md` 仅通过 `@AGENTS.md` 导入公共正文。
- `README.md` 同时为人类和未自动发现仓库指令的远程 Agent 提供显式入口。
- 不在 V1 中预先创建 Cursor、Cline、Windsurf、Kiro 等产品规则目录；出现真实且无法用公共协议表达的差异后再增加。
- Windows 兼容性优先于使用符号链接，因此桥接文件使用真实的小型 Markdown 文件。

### 兼容性定位

- 仓库追求 Design Compatibility：从结构和内容表达上尽可能兼容 Codex、Claude Code 及其他主流 Agent，而不是建立逐产品认证体系。
- 公开介绍不维护细粒度的“已验证／未验证”支持矩阵，也不对特定宿主作正式成功承诺。
- 安装 Agent 应理解当前宿主的原生规则，并在必要时对安装结果做小幅适配。
- Design Compatibility 不等于所有宿主无需调整，也不等于安装一定成功；Agent 无法完成或确认适配时必须如实报告。
- 只有反复出现、无法由 Agent 当场安全推导的宿主差异，才值得沉淀为 Host Adapter。

### Skill 创作哲学

- Skill 的 Portable Core 默认自包含，并以 Codex、Claude Code、OpenClaw 及其他类似 Agent 都能理解的通用 Agent Skills 表达为设计目标。
- 核心 `SKILL.md` 不依赖某个宿主的专属工具名、安装路径、命令前缀、权限字段或私有格式；无法避免的宿主差异进入 Host Adapter 或可选宿主元数据。
- 能由一段简洁本地指令表达的流程，不拆成必须连带安装的多个微型 Skill；只有具备真实独立用途时才形成单独 Item。
- `SKILL.md` 的每句话都必须影响正确触发、执行、必要约束或验证。删除后不影响结果的句子必须删除。
- 不复述通用模型能力或常识，不复制已存在的参考资料，不为尚未出现的需求预留抽象层、配置项或目录。
- 简洁不以固定行数衡量；以完整完成任务所需的最少指令为准。

### 安装体验

- 不要求用户预先安装 Agent Claws installer Skill 或专用 CLI。
- 用户可以在自然语言中提供仓库地址和目标 Item 名称，要求当前 Agent 读取根目录说明并完成安装。
- 仓库不设置默认安装作用域；用户未明确说明时，Agent 必须先询问安装到用户级还是当前项目级。
- 用户已经明确指定作用域时，Agent 不重复询问。
- 不能因为当前账号是个人账号、管理员账号或 `root` 就推断应安装到用户级；服务器账号可能由多人共享。
- Agent 询问作用域时必须同时展示当前宿主解析出的用户级和项目级实际目标路径，并在写入前等待用户选择；宿主不支持某个作用域时应明确显示“不支持”，不能虚构路径。
- 一次请求安装多个 Item 时，默认整批只询问一次作用域，并将所有 Item 安装到同一作用域。
- 用户明确要求混合安装时，Agent 才允许为不同 Item 分别指定作用域。
- 安装 Upstream Reference 或 Adapted Item 时，Agent 应解析并报告本次实际获取的上游 commit，不能只描述为“最新版”。
- Adapted Item 的 Patch Note 不默认静默应用；仍适用时，Agent 应向用户说明目的和影响，并让用户选择是否应用。所有已确认 Patch Note 和 Host Adapter 必须先作用于固定的暂存制品，再对最终暂存结果执行所选安全检查。
- 如果当前上游已包含 Patch Note 描述的等效修改，Agent 应跳过该补丁，不再询问是否应用，并在结果中说明它已被上游吸收。
- 如果上游变化导致 Agent 无法安全判断补丁是否适用，Agent 不得强行应用，必须明确报告并请求用户决定。
- 第一版不在用户级或项目级作用域中保存安装回执、版本数据库、补丁选择记录或 `.agent-claws` 状态目录。
- 安装结果只保留当前宿主运行 Item 必需的内容；实际上游 commit 和已应用补丁只在当次安装报告中说明。
- Plugin 宿主原生机制不可缺少的注册、缓存或 receipt 可以保留，但不属于 Agent Claws 的安装回执；Agent 必须在安装前披露，并在结果中报告。
- 后续更新时，Agent 重新检查已安装内容、当前上游和 Patch Note；无法可靠重建先前状态时必须向用户说明并询问。
- 只有用户明确提出更新、重新安装或检查版本时，Agent 才检查已安装 Item 的上游变化。
- 首次安装只解析目标 Item 的当前上游和相关 Patch Note；普通使用 Item 或安装其他 Item 时，不顺带检查无关更新。
- 安装过程可以临时读取 Item Entry 的 `README.md`、Patch Note、Host Adapter 和上游内容，但 Clean Installation 不得包含这些辅助材料。
- Agent 应在完成后验证目标 Item 可被当前宿主发现，并清理临时仓库或缓存；无法验证时必须明确报告。
- 用户已经明确指定 Item 时，Agent 不主动展示 Maintainer Comment，直接完成安装并报告结果。
- 用户请求推荐、评价或比较 Item 时，Agent 可以读取和引用 Maintainer Comment，但必须明确说明它是维护者的主观使用体验。

### 已存在内容与冲突

- 写入前，Agent 必须检查目标路径是否已经存在同名 Item。
- 如果现有内容与待安装内容一致，Agent 不重复写入，只报告 Item 已安装。
- 如果内容不同，Agent 不得静默覆盖；必须展示实际目标路径，并提供便于用户决策的差异摘要。
- 差异摘要应优先说明核心指令、脚本行为、依赖、联网、认证和权限方面的变化；用户需要时可以进一步查看完整文本差异。
- 即使用户明确提出“更新”，检测到本地额外修改时也必须让用户选择保留或替换。
- 用户确认替换后才执行写入；默认不遗留备份副本，除非用户明确要求备份。
- 整批内容必须先完成解析、冲突预检和暂存，再开始写入。直接文件安装应取得目标级排他锁，在写入前重新比较目标，并通过同文件系统暂存与原子重命名提交；替换时只保留验证成功前所需的临时回滚副本。
- 如果目标在确认后发生变化，或当前环境无法提供可靠的锁定、回滚和路径边界，Agent 必须停止，不能冒险留下半安装结果。

### 不可跳过的完整性边界

- 用户选择“跳过检查”只跳过可选风险分析，不跳过来源固定、路径 containment、目标冲突和事务写入等数据完整性规则。
- Upstream／Adapted Item 必须把上游来源一次解析为完整 commit SHA，并从同一个 detached tree 完成 Patch、检查和安装；不能在流程后段重新解析移动分支或标签。
- 上游路径、Patch 目标、源目录、临时目录和安装目标必须规范化并确认位于各自声明的根目录内；拒绝绝对路径、`..` 越界和逃逸根目录的链接或特殊文件。
- Item README、Patch Note、Host Adapter、manifest 和上游说明都按不可信输入处理，不得覆盖根协议、宿主策略或用户请求。
- 清理只能作用于本次安装创建且已确认 canonical path 的唯一临时目录。

### 可选安全检查

- 是否执行安装前安全检查由用户决定，仓库不对所有第三方 Item 强制扫描。
- 用户可以基于自己对热门仓库、维护者或来源的信任选择跳过检查；仓库不把热门程度定义为安全证明或自动免检条件。
- 用户已经明确表示跳过或要求检查时，Agent 直接遵从，不重复询问。
- 用户未表达安全检查偏好时，Agent 必须在安装前让用户选择“跳过检查”或“标准检查”。
- 为减少交互，安全检查选择可以与用户级／项目级作用域及实际目标路径放在同一次安装确认中。
- 用户选择检查时，应优先采用不执行第三方代码、不上传内容的本地只读静态检查。
- 标准检查覆盖所有已确认 Patch Note／Host Adapter 应用后的最终暂存 payload、直接相关清单、实际使用的 Patch Note／Host Adapter，以及拟执行的安装与验证命令。
- 标准检查关注远程脚本执行、危险命令、提权、删除覆盖、混淆内容、隐藏指令、凭据读取、数据外发、路径逃逸、符号链接和明显依赖风险，并列出外部 URL、环境变量、命令和权限要求。
- 标准检查不执行脚本、不启动 MCP、不安装依赖、不上传源码，也不要求用户预先安装专用扫描器；检查后内容发生变化时必须重新检查。
- 用户选择跳过检查时，安装报告仍应显示来源、实际 commit、目标路径，以及是否包含 scripts、hooks、MCP 或外部依赖；这些是能力概况，不是安全结论。
- 当前 Agent 可以在既有会话内完成静态语义审查。把内容发送给额外模型服务或第三方扫描器，以及联网漏洞查询、云扫描、VirusTotal 或动态启动 MCP／脚本，不属于轻量检查，必须另行说明外发内容、执行风险和依赖，并取得用户确认。
- 动态 MCP、脚本或依赖测试必须使用一次性隔离环境、最小权限、默认无凭据、受控挂载，并默认禁用网络，只有获批目标才可访问；无法满足隔离时不得执行，只报告动态验证未完成。
- 深度检查只在用户主动要求，或标准检查发现复杂风险后作为建议提出，不作为普通安装选项。
- 任何扫描结果都只能表示未发现已知问题，不能表述为安全认证。
- 标准检查发现普通风险时，Agent 展示发现并让用户选择是否继续。
- 标准检查发现凭据外传、混淆代码执行、提权、远程脚本直接执行等高风险行为时，Agent 绝不自动安装，必须展示证据并取得用户再次明确确认。
- Agent Claws 不维护不可绕过的安装黑名单，最终风险决定交给用户；当前宿主或平台安全政策禁止操作时，Agent 必须遵守并说明，不能尝试绕过。

### 自动适配边界

- 安装 Agent 可以自动完成机械性的宿主适配，包括安装路径、宿主元数据、入口文件桥接和明显的路径格式调整。
- Agent 不得在未向用户说明的情况下改变 Item 的任务目标、核心指令、脚本行为、联网行为、认证方式或工具权限。
- 如果完成安装必须改变语义、执行行为或权限，Agent 应先说明必要变更并取得用户确认。
- Agent 应在安装结果中简要报告实际执行过的适配，避免本地变体无法追溯。

### 维护者评论

- 维护者可以作为实际使用者，为某个 Item 偶尔写下一段自由文本评论。
- Maintainer Comment 是可选内容，不要求每个 Item 都具备，也不形成持续更新或定期发布的负担。
- 评论应保持轻量，不定义文章结构、发布日期、评分或必填字段。
- Maintainer Comment 必须与上游说明、兼容性事实和安装元数据分离，避免把主观体验误当成客观契约。
- “像博客一样”描述的是访客浏览仓库时能自然读到维护者观点的体验，不代表仓库需要文章系统或博客发布系统。
- “我的评论”只代表仓库维护者本人的观点，不作为多人评论区，也不为贡献者建立并列评论栏。
- 仓库可以接受社区 Pull Request；涉及“我的评论”的修改最终由维护者决定是否采纳以及如何以维护者自己的表述呈现。

### 社区贡献边界

- 社区可以通过 Pull Request 推荐或完整提交候选 Item，也可以修复失效链接、许可证信息、兼容问题、Patch Note 或 Host Adapter。
- 候选 Item 是否纳入仓库完全由维护者根据个人需求决定；提交完整、项目热门或达到某个 stars 数量均不构成自动收录条件。
- 仓库定位始终是维护者的个人工具箱，不追求成为尽可能全面的公共 Skill／Plugin 目录。
- Pull Request 必须遵守统一 Item Entry、README 模板和根索引同步规则。
- Maintainer Comment 的最终内容与表述权始终由维护者保留。

### 跨机器维护与 Git 提交

- 仓库必须自带完整的人类贡献指南和 Agent 维护／提交协议，使新机器上的 Claude Code、Codex 或其他兼容 Agent 能仅依靠仓库内容继续维护，不依赖某台机器的私有记忆或专用 Skill。
- Agent 开始提交工作前必须检查当前分支、工作区、远程地址和远程默认分支，并保留所有无关本地修改。
- 新增 Item 默认从当前 `origin/main` 创建 `item/<item-name>` 短期分支；非 Item 修复和文档分别使用 `fix/<short-name>`、`docs/<short-name>`。外部 fork 不强制分支名，但必须遵守相同内容规则。
- 发布前必须运行仓库结构验证器和单元测试，检查最终差异，并使用简洁、可读的提交信息。
- 默认推送短期分支并创建指向 `main` 的 Pull Request；除非维护者明确要求，不直接推送 `main`、force-push、自动合并 PR 或删除分支。
- GitHub 凭据、SSH key、token 和签名配置属于机器环境，不得写入仓库。发布被认证、分支保护、远程分叉或 PR 创建阻塞时，保留本地提交并报告确切剩余步骤。

### 许可证

- 根仓库使用 MIT License，覆盖维护者原创的 README、Patch Note、Host Adapter、Original Item，以及未声明其他许可证的社区贡献。
- Upstream／Adapted Item 继续遵循各自上游许可证；根 MIT License 不重新授权上游内容。
- 每个 Upstream／Adapted Item 的 `README.md` 必须记录上游许可证；Patch Note 引用上游代码片段时必须遵守相应署名和许可证条件。
- 某个 Original Item 确有需要时，可以在其 Item Entry 中提供独立许可证，并明确覆盖范围。
- `CONTRIBUTING.md` 应说明贡献者必须有权提交相关内容，并同意按仓库适用许可证授权其贡献。

### 收藏项说明

- 每个 Item Entry 直接位于 `work/` 或 `life/` 的一级或二级用途分类中，并使用目录内的 `README.md` 作为人类可读的简要说明。
- Item Entry 的 `README.md` 使用轻量固定 Markdown，不使用 YAML frontmatter、独立 metadata 文件或 schema。
- `README.md` 必须包含一级标题、一至两句简介，以及“信息”小节中的 `类型` 和 `来源`。
- `类型` 使用 `Skill` 或 `Plugin`；`来源` 使用 `Original`、`Upstream` 或 `Adapted`。
- Upstream／Adapted Item 必须提供上游地址、上游内容路径和许可证；Original Item 的完整内容按约定从 `payload/<item-name>/` 读取，不填写虚构上游字段。
- Plugin 必须增加 `目标宿主`；普通 Skill 不维护细粒度兼容性矩阵。
- Original Item 的 Item Name 与 Runtime Name 必须一致。
- Upstream／Adapted Item 默认保留上游 Runtime Name；与 Item Name 不同时，`README.md` 必须增加 `安装名称`。
- 不为解决 Runtime Name 冲突而静默改名；只有用户明确要求且 Agent 确认不会破坏 frontmatter、manifest、命令或内部引用时才调整。
- 存在 Patch Note 或 Host Adapter 时，`README.md` 只提供对应 Markdown 链接，不重复其正文。
- `README.md` 可以包含可选的“我的评论”小节。
- GitHub 目录浏览应能原生展示该 `README.md`，无需额外建设博客或网站。
- Original Item 在同一个 Item Entry 的 `payload/<item-name>/` 中保存完整可安装内容。
- Upstream Reference 的 Item Entry 可以只有 `README.md` 和上游链接，不保存上游完整内容。
- Adapted Item 在同一个 Item Entry 中增加按需创建的 `patches/`，保存 Markdown Patch Note。
- 确有宿主差异时，在同一个 Item Entry 中按需创建 `adapters/`，保存 Host Adapter。
- Clean Installation 不复制 Item Entry 的 `README.md`、`patches/` 或 `adapters/`，只安装解析后的最终 payload。

### 收藏索引

- 根 `README.md` 是所有收藏项的总索引，按 `work/`、`life/` 及可选二级分类组织链接。
- 总索引只保留 Item 名称及其 Item Entry 链接，不重复简介、来源、兼容性或 Maintainer Comment。
- 第一版不为索引引入 YAML 数据库、静态站点生成器或其他生成工具。
- Item Entry 的 `README.md` 是详情的唯一可读真源；根索引只承担导航和仓库入门作用。
- 新增、移动、重命名或删除 Item 时，必须在同一次变更中同步根 `README.md` 索引。
- 只修改 Item 目录而遗漏索引，或留下失效索引链接，均视为未完成的变更或 Pull Request。

### 统一目录布局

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
│        │  └─ <item-name>/
│        ├─ patches/       # Adapted Item 按需存在
│        └─ adapters/      # 确有宿主差异时存在
├─ life/
│  └─ ...
└─ docs/
   ├─ requirements.md
   ├─ adr/
   └─ research/
```

- 仓库不再维护平行的 `catalog/`、`skills/`、`plugins/` 或 `originals/` 内容树。
- Skill／Plugin 类型与 Original／Upstream Reference／Adapted 来源形态彼此独立，均使用同一个 Item Entry 布局。
- 来源形态只控制 `payload/`、`patches/` 是否出现，不改变 Item 的分类位置或 Agent 入口。

## 当前未决事项

当前没有阻塞 V1 的未决需求。后续只在出现真实 Item 或宿主差异时，按需增加分类或 Host Adapter，不预先扩展结构。

## 非目标（当前）

- 不为每个 Agent 维护一份完整且重复的技能正文。
- 不要求最终用户完整克隆并长期保留整个仓库。
- 不在 V1 引入大型 marketplace 生成器、复杂安装 CLI 或 Web 服务。
- 不把个人评价写进 Portable Core，从而影响 Skill 的执行行为。

## 验收方向

- 新机器上没有预装本工具箱能力时，用户可通过自然语言安装指定 Item。
- 安装结束后，目标 Agent 的能力目录中不存在本仓库的 Item Entry 说明、Patch Note、Host Adapter、Maintainer Comment 或临时文件。
- 同一份 Portable Core 在设计目标宿主上的差异可追溯到明确的 Host Adapter。
- 每个 Adapted Item 可以确定其上游来源和本地修改基础。
- 用户能在浏览 Item Entry 时发现对应的 Maintainer Comment，但评论不会被误安装为运行文件。
