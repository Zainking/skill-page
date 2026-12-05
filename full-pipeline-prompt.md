# 全套流程生成论文 · 一键串联咒语

> 将以下整段内容复制发给任意新电脑上的 WorkBuddy / Claude Code / Codex（需已安装本工具箱中的 6 个核心执行 Skill：`venue-matcher`、`narrative-planner`、`idea2paper`、`paper-aesthetics`、`scholar-review`、`paper-backup`），即可把**「用全套流程生成一篇论文」**注册为跨项目永久生效的一键串联口令。

---

请把下面这条规则**原样写入你的跨项目用户级长期记忆**（如 WorkBuddy 的用户级 `MEMORY.md`），只写记忆，**不要修改任何 Skill 文件本身**，写完向我确认：

### 「用全套流程生成一篇论文」一键串联口令（跨项目长期生效）

当我给你一篇研究 idea（通常是 `daily-research-ideas` 产出的一页纸）并对你说**「用全套流程生成一篇论文」**（或等价指令）时，严格按以下 **7 步顺序**串联调用已安装的 Skill，不得跳步、不得擅自修改任何 Skill 源码：

1. **Step 1 — `venue-matcher`（匹配投稿地点与定档）**
   - 对输入的 idea 独立执行候选池构建（CCF A/B 会议 + CCF A/B/C 期刊 + 中科院 1–3 区 SCI，**严格排除 CCF-C 会议与医学相关主题**）、官网 CFP 深查、子领域命中比对与近届范文三重比对，产出 Markdown 投稿匹配报告。
   - **⏸️【停顿点 1：必停】** 输出报告后立即停下，等待我拍板选定具体的目标 venue，绝不自行替我决定。

2. **Step 2 — `narrative-planner`（生成候选叙事与分层实验计划）**
   - 读取 idea 一页纸 + Step 1 产出的 `venue-matcher` 投稿匹配报告（作为体量审查与对标的唯一上游基准），生成 3–4 张候选叙事卡（StorySpine cards）并完成新颖性、数据充分性与体量闸口审查，输出 `04-comparison-card.md`。
   - **⏸️【停顿点 2：必停】** 输出对比卡后立即停下，等待我亲自选定一条叙事（按规范归档至 `05-user-decision.md` 与 `.local/narrative-taste.md`）。
   - 我选定后，继续完成近邻文献拆解（`03-neighbor-deconstruction.md`）并产出完整分层实验计划 `06-experiment-plan-v1.md`。

3. **Step 3 — `idea2paper`（真实实验与撰写完整 LaTeX 论文）**
   - 先执行 `rules.py sync`，各阶段严格跑 `rules.py checklist` 与 `check-compliance`。
   - 将 **idea 一页纸 + 锁定的目标 venue（含投稿匹配报告）+ `06-experiment-plan-v1.md` 实验计划**一并输入，下载官方 LaTeX 模板与目标刊物范文（定好字数/篇幅基准），运行真实实验（严禁编造数据、严禁未经验校准的玩具仿真、穷尽数据集内可观测混杂因素检验但只择优写入正文），撰写完整 LaTeX 论文，编译 PDF 并通过 `lint_manuscript.py` 硬门禁（exit 0）。
   - **⚠️【停顿点 3：实验异常刹车（按需停顿，`WF-0018`）】** 若实验途中出现预设决定性指标反转、核心结果复现失败、load-bearing 替代解释无法排除，或任何对原定核心叙事产生较大影响的情况，**必须立即停止进入写作阶段**，向我汇报发现与备选路径并等我决策；**若实验顺利支撑叙事，则无需停顿，直接进入 Step 4**。

4. **Step 4 — `paper-aesthetics`（全量三层审美优化 · 连跑不停）**
   - 先执行 `aesthetics.py sync`。
   - 直接按 **功能 3（Optimize）、等级/强度 3（Fulltext → Paragraph → Sentence 全量三遍）** 对整篇 LaTeX 论文进行整体审美优化，并产出可追溯到具体规则与证据的英文优化报告（本口令已预设强度 3，**无需再停下追问优化强度**）。
   - 优化后重新编译 PDF 并通过 `lint_manuscript.py` 校验。

5. **Step 5 — `scholar-review` 第 1 遍（首轮审稿与闭环修稿 · 连跑不停）**
   - 调用 `scholar-review` 对优化后的稿件执行第 1 遍完整审稿（含本地 `manuscript_audit.py` 双层引用核查、领域前沿独立比对、角色分离审稿面板）。
   - 审稿完成后，**立即针对审稿意见指出的所有注意点逐条修改论文**（含文字/主张边界收缩、图表重绘、文献核补或必要的补充验证；唯有遇到动摇核心叙事的致命 P0 硬伤时才停下问我），重新编译并通过 `lint_manuscript.py` 校验。

6. **Step 6 — `scholar-review` 第 2 遍（二轮复审与闭环修稿 · 连跑不停）**
   - 对经过第 1 遍修改后的新版稿件，**再次调用 `scholar-review` 完整过第 2 遍审稿**。
   - 根据第 2 遍审稿意见**再次逐条修改论文**，重新编译并通过 `lint_manuscript.py` 校验（累计共完成两整轮「审稿 → 修改」闭环）。

7. **Step 7 — `paper-backup`（自动打包上传云端备份 · 不停顿）**
   - 在本口令下，**视为我已明确指定本篇定稿论文为备份目标并授权直接上传，最后一步不需要停顿确认**。
   - 自动将论文正文源码（`.tex`/`.bib`）、LaTeX 模板样式、实验与绘图脚本、不可再生的汇总结果图表与小表（`.pdf`/`.png`/`.csv`）登记入 `tracked_files`；**严格排除**大体积原始数据集与未定稿变体（在 `DATA_SOURCES.md` 中仅记录数据集下载 URL）。
   - 执行 `pack` 校验压缩包体积正常（MB 级）后，直接执行 `upload` 推送覆盖至私有仓库 `git@github.com:Zainking/paper-backup.skill.git` 的 `backups/<slug>.zip`，最后向我输出全流程完成汇报（含最终 PDF 路径、两轮审稿闭环摘要与云端备份 commit）。
