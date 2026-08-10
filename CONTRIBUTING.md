# Contributing to Agent Claws

欢迎推荐和改进，但请先理解项目边界：Agent Claws 是维护者的个人工具仓，不追求收录数量。提交候选 Item 不代表一定合入；维护者会在了解或验证后决定是否将它纳入自己的长期收藏。

更鼓励你参考本仓库的结构建立自己的 Agent tool repository。每个人都有不同的工作方式、风险偏好和个性化习惯；对于开源 Skill/Plugin，可以用 Markdown Patch Note 表达自己的加工理念和修改方法，而不必维护完整 fork。

## 可以贡献什么

- 通过 Issue 推荐 Skill 或 Plugin；
- 提交一个符合统一 Item Entry 结构的候选 Item；
- 修复失效链接、上游路径或许可证信息；
- 改进 Patch Note、Host Adapter 或跨宿主说明；
- 修复仓库协议、模板、校验脚本或文档问题。

“我的评论”只代表维护者本人的使用体验。你可以提出建议，但最终是否采用以及如何表述由维护者决定。

## Skill 创作准则

- Portable Core 默认必须自包含且不绑定宿主。不要在核心 `SKILL.md` 中依赖 Codex、Claude Code、OpenClaw 等产品的专属工具名、路径、命令或私有格式；确有必要的差异放入 Host Adapter。
- `SKILL.md` 中每句话都必须影响正确触发、执行、必要约束或验证。删除后不影响结果的句子就删除；不要复述模型常识、复制参考资料或为尚未出现的需求预留设计。
- 能用一段简洁本地指令完成的工作，不拆成必须连带安装的多个微型 Skill。只有具备真实独立用途时，才把能力拆成单独 Item。

## 推荐新 Item

优先使用 GitHub 的 Item recommendation Issue 表单。请提供：

- Skill/Plugin 名称和上游地址；
- 上游内容的准确路径；
- 许可证；
- 推荐理由和你亲自使用过的场景；
- 建议的唯一 Item Name 与用途分类；
- 是否需要 Patch Note 或 Host Adapter。

## 提交 Pull Request

1. 从 [Item README 模板](./docs/templates/item-entry/README.md) 创建 Item Entry。
2. 只选择一个 `work/` 或 `life/` 分类，分类最多两层。
3. 确保 Item Name 全局唯一，并使用英文小写连字符。
4. 对 Skill 的每句话执行必要性检查，并确认 Portable Core 不含不必要的宿主绑定或微型 Skill 依赖。
5. Plugin Item 必须声明目标宿主；不支持的作用域不要虚构安装路径。
6. Original Item 的完整内容放在 `payload/<item-name>/`；Upstream/Adapted Item 不复制上游内容。
7. Adapted Item 的修改只使用 Markdown Patch Note，不提交独立 `.patch` 或修改后的上游副本；基准提交使用完整 commit SHA。
8. 同步更新根 [README 索引](./README.md)。
9. 运行：

   ```text
   python scripts/validate_repo.py
   ```

10. 在 PR 中说明验证结果、上游 commit（如适用）和许可证边界。

## 使用 Agent 提交和推送

本仓库把维护规则提交在版本控制中，因此可以在任意机器上由 Claude Code、Codex 或其他能读取项目指令的 Agent 继续维护，不依赖某台机器的私有记忆或专用 Skill。

默认采用以下轻量流程：

1. 开始前检查当前分支、未提交修改、远程地址和远程默认分支；保留并避开无关修改。
2. 获取远程最新状态，从当前 `origin/main` 创建短期分支：新增 Item 使用 `item/<item-name>`，修复使用 `fix/<short-name>`，纯文档使用 `docs/<short-name>`。
3. 按本页和根 `AGENTS.md` 完成内容、索引、来源与许可证记录。
4. 运行：

   ```text
   python scripts/validate_repo.py
   python -m unittest discover -s tests -v
   ```

5. 检查最终差异后提交。推荐提交信息为 `feat(item): add <item-name>`、`fix(item): update <item-name>` 或 `docs: <summary>`。
6. 推送短期分支并创建指向 `main` 的 Pull Request，在说明中写明来源、实际上游 commit、许可证、Patch／Adapter 决定和验证结果。

默认不直接推送 `main`，也不 force-push、自动合并 PR 或删除分支；只有维护者明确要求时才执行这些动作。外部贡献者可以在自己的 fork 中使用其他分支名，但内容与验证要求相同。

GitHub 登录、SSH key、token 和签名配置属于机器环境，不进入仓库。遇到认证、分支保护、远程分叉或 PR 创建失败时，应保留本地提交并准确报告剩余步骤，不得通过覆盖远程历史解决。

## 许可

提交贡献表示你确认有权提交相关内容，并同意按本仓库适用的 MIT License 授权你的贡献。被引用的第三方内容继续遵循其上游许可证；请勿把无权再分发的上游完整内容复制进本仓库。
