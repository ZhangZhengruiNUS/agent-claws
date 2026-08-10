# Agent Skill 安装前安全检查调研

状态：2026-08-10 调研结论；已由 ADR 0006 采纳为 V1 安装策略基础。

## 结论

主流平台没有“热门仓库自动免检”的统一标准。官方实践更强调来源信任、能力透明、最小权限和高风险操作确认；开源 Skill 扫描器则普遍采用快速静态分析加可选的 LLM、云端或动态分析。对 Agent Claws 而言，安全检查应由用户选择，选择检查后的默认方案应是本地、只读、静态且不执行被检查内容。

## 官方平台做法

- Claude Code 要求用户在安装前信任插件来源，并说明第三方插件可能包含 skills、hooks、MCP、LSP 和其他文件，Anthropic 不保证它们按预期工作：<https://code.claude.com/docs/en/discover-plugins>
- Claude Code 的安全模型通过权限、网络批准、新代码库和新 MCP 信任确认来约束执行；第三方 MCP 不由 Anthropic 管理或审计：<https://docs.anthropic.com/en/docs/claude-code/security>
- OpenAI 对插件的安全建议包括确认外部系统、读写能力、敏感动作确认，以及法律、隐私、数据驻留和供应商审批：<https://help.openai.com/en/articles/20001256-plugins-in-codex/>
- GitHub Copilot 插件可以包含 agents、skills、hooks、MCP 和 LSP，因此安装前需要理解实际加载的能力，而不能只看 Skill 描述：<https://docs.github.com/en/copilot/concepts/agents/about-plugins>

## 主流开源方案

### Cisco AI Defense Skill Scanner

项目：<https://github.com/cisco-ai-defense/skill-scanner>

- 面向 Agent Skills 的开源扫描器，核心覆盖静态规则、YARA、字节码和 shell pipeline 分析。
- 行为数据流、LLM、VirusTotal 和云端扫描均为可选增强。
- 支持命令行、SARIF、GitHub Actions 和 pre-commit。
- 官方明确说明它是 best-effort detection；无发现不代表安全。

适合本仓库的用法：用户主动要求工具扫描时，可优先使用不执行 Skill 的本地核心分析；不应默认启用需要凭据或内容外发的引擎。

### NVIDIA SkillSpector

项目：<https://github.com/nvidia/skillspector>

- 静态层覆盖 prompt injection、数据外传、凭据读取、提权、危险命令、混淆代码、依赖供应链、MCP tool poisoning 等类别。
- 支持 `--no-llm`，不执行被扫描 Skill；可选 LLM 用于语义分析和降低误报。
- OSV 查询会向外部服务发送依赖名称和版本；LLM 模式会把符合分析条件的文件内容发给所配置的模型服务。
- 将结果映射为 `SAFE`、`CAUTION`、`DO_NOT_INSTALL`，但最终门禁策略仍由集成方决定。

适合本仓库的用法：作为可选的较完整静态扫描器；默认使用本地静态模式，联网和 LLM 能力另行确认。

### Snyk agent-scan

项目：<https://github.com/snyk/agent-scan>

- 面向 Skill 和 MCP 配置，关注 prompt injection、tool poisoning 和组合风险。
- MCP 动态检查可能执行配置中的命令，并可能与外部服务交互。
- 官方建议不可信配置放到 Docker、虚拟机或一次性环境，并通过交互确认执行。

适合本仓库的用法：不作为轻量默认检查。只有用户明确要求动态检查并具备隔离环境时才考虑使用。

## 推荐的检查层级

### 跳过检查

用户明确表示信任来源时可以选择。安装报告仍应显示来源、实际 commit、目标路径，以及是否包含 scripts、hooks、MCP、外部依赖等能力概况，但不开展安全结论分析。

### 标准检查

默认的可选检查方式：

- 检查已应用用户确认的 Patch Note／Host Adapter 后、即将安装的最终暂存 payload，以及直接使用的控制说明和清单；不扫描整个无关上游仓库。
- 读取 `SKILL.md`、manifest、scripts、hooks、MCP 配置和依赖声明。
- 检查远程脚本执行、`exec`／`eval`／subprocess、提权、删除覆盖、代码混淆、隐藏 Unicode、提示注入、凭据或环境变量读取、数据外发、路径逃逸、符号链接和明显的依赖风险。
- 列出外部 URL、网络域名、所需命令、环境变量和权限。
- 不执行脚本，不启动 MCP，不安装依赖，不上传源码；检查后 payload 再次变化时重新检查。
- 给出命中文件和原因，让用户决定是否继续。

### 深度检查

仅在用户明确要求，或标准检查发现复杂风险后提出：

- 可使用 Cisco Skill Scanner 或 NVIDIA SkillSpector 的增强模式。
- 联网查询依赖漏洞、调用当前会话之外的额外模型、VirusTotal 或其他云服务前，必须说明会外发哪些内容。
- 动态 MCP 或脚本测试必须放在一次性隔离环境中，以最小权限、默认无凭据和受控挂载运行；网络默认关闭并逐项目标批准。无法隔离时不执行。
- 深度检查仍不是安全认证。

## 不采用的做法

- 不按 GitHub stars、下载量或“热门”标签自动判断安全。
- 不在用户选择“跳过”后暗中运行完整检查。
- 不为一次轻量检查自动安装长期驻留的扫描服务。
- 不直接执行第三方 install script 来判断其是否安全。
- 不把扫描器的 `SAFE` 或“无发现”显示成安全保证。
