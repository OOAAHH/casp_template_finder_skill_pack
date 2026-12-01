# CASP Template Finder Codex Skill 工作流整合设计

> 2026-12-01 交付更新：当前入口与运行规则以根目录 `SKILL.md` 和 `README.md` 为准。本次仅补齐单代理入口、辅助脚本、格式校验和两类离线样例；下文保留历史整合方案，未声明所有未来阶段已实现。Maigret 为未附带的可选组件。

## 1. 设计目标与非目标

本文是 `casp_template_finder_skill_pack` 的整合设计文档，目标是把网页端形成的 CASP target 模板发现经验、当前 Maigret CASP target 线索生成能力，以及 R2345/R10C03 的长链证据追踪案例，整合为一个可由 Codex 执行的 skill 工作流。

默认形态是 **Codex 单体优先工作流**：一个 Codex agent 按阶段完成 target intake、弱信号提取、检索、证据归一、模板分层、建模约束整理和报告生成。现有多代理 prompt 保留为 full mode 扩展，但不作为默认执行前提。

### 目标

- 将 `SKILL.md`、checklists、schemas、examples、templates 和 prototype scripts 组织成一条可执行的 Codex skill 工作流。
- 明确 Maigret 在该工作流中的角色：只负责公共线索和 query pack 生成，不直接给出模板或同源结论。
- 将 R2345/R10C03 纳入回归案例，作为「弱模板 / 负结果 / 功能上下文 / 禁止过度确认」的代表样例。
- 让后续实现者可以按本文修改 skill 文件、补充输出模板、增加验证用例，而不需要重新判断总体架构。

### 非目标

- 本阶段不设计批量 CLI 优先的自动化系统。
- 本阶段不改动 Maigret 主程序、现有 schema 或 prototype scripts。
- 本阶段不把 R2345/R10C03 写成 source-confirmed 或 exact template confirmed。
- 本阶段不要求默认使用 `spawn_agent` 或并行子代理。

## 2. 现有材料分层

现有材料应按三层理解，而不是混在一起。

### Codex skill 层

位置：`reports/casp_template_finder_skill_pack/skill/`

职责：

- 规定 agent 如何思考、检索、验证和报告。
- 保留硬规则：证据与推理分离、负结果记录、模板角色分层、PDB/EMDB sanity gate、local motif 与 global scaffold 分离。
- 以 checklists 和 prompts 作为执行辅助，不要求每次都拆成多个独立 agent。

权威入口：

- `SKILL.md`
- `docs/CHECKLIST_FULL.md`
- `skill/checklists/*.md`
- `skill/prompts/*.md`

### Evidence contract 层

位置：`reports/casp_template_finder_skill_pack/skill/schemas/`

职责：

- 定义目标画像、证据项、候选模板、排序模板和最终报告的最小结构。
- 支持 Codex 在手工/半自动执行时产出可复核文件。
- 为后续自动化框架或 CLI 留接口，但当前不要求实现完整 evidence graph。

核心输出：

- `target_profile.json`
- `evidence_table.json`
- `ranked_templates.json`
- `modeling_constraints.md`
- `final_report.md`

### Maigret lead-generation 层

位置：

- `utils/casp_target_maigret.py`
- `docs/casp-target-maigret.md`
- `reports/casp_target_maigret/<target>/`

职责：

- 从 CASP target ID、alias、description、sequence 等输入生成 username-like candidates、public web query pack 和 FASTA。
- 运行 Maigret 扫描公开 username/profile 风格线索。
- 保存 manifest、query pack、Maigret report、sequence FASTA 和原始结果。

边界：

- Maigret 命中是 public lead，不是结构模板证据。
- 社交账号、用户名、模糊搜索命中不能直接进入 `ranked_templates`。
- 只有经过 CASP metadata、sequence、structure database、literature 或 supplement 交叉验证后，才能转化为 evidence item。

## 3. Codex 单体优先工作流

默认工作流分为 8 个阶段。每个阶段都可以由一个 Codex agent 顺序完成；只有用户明确要求 full mode 或目标规模过大时，才拆成子代理。

### 阶段 0：Target intake

输入：

- CASP target ID
- FASTA sequence
- residue count
- raw target name
- raw organism field
- method
- additional information
- paired/alt target note（如有）
- 用户提供的本地文件（如有）

输出：

- `target_profile.json`
- 原始输入保存路径
- intake negative notes（例如：缺少 additional information）

检查点：

- metadata residue count 与 cleaned sequence length 必须对齐或记录差异。
- raw organism 与 normalized organism 都要保留。
- 如果 target name 或 additional information 含有 state、mutant、local motif、paired target 等线索，必须进入 `weak_signals`。

### 阶段 1：弱信号提取

提取类别：

- 异常拼写或 organism wording
- state words：`precat`、`postcat`、`apo`、`holo`、`RNP`、`lariat`、`DNA-bound` 等
- construct words：`mutant`、`variant`、`modified`、`in vitro selected` 等
- local/lab nomenclature：`C7.2`、`Ta.it.I1`、`P.li.LSUI2`、`R10C03` 等
- residue count、chain composition、paired target、alt conformation note

输出：

- `weak_signals` 列表
- 每个弱信号的初步类型：`state`、`local_motif`、`clone_label`、`organism_spelling`、`construct_logic`、`paired_relation`、`sequence_anchor`

规则：

- 弱信号必须保留，但不能直接升级为结论。
- local motif 不能当成 global scaffold。
- clone-like label 不能自动等同于 source confirmation。

### 阶段 2：查询计划生成

默认使用 `scripts/query_generator.py` 的思想扩展查询，而不是只搜索 target ID。

查询类别：

- CASP target ID 与 target name
- raw organism 与 normalized organism
- target name + residue count
- state/family/motif 组合
- sequence prefix/suffix/full sequence
- paired target ID
- local motif exact label
- supplement、chemical mapping、secondary structure、Rosetta/SWA/FARFAR 等方法词

Maigret 接入：

- 如果目标缺少公开模板或 source 信息，可先运行或复用 `utils/casp_target_maigret.py` 生成 query pack 和 FASTA。
- Maigret 输出进入 `candidate_leads`，不直接进入 `ranked_templates`。

### 阶段 3：检索与证据采集

优先来源：

- CASP target page
- RCSB/PDB、PDBe、EMDB
- PubMed、PMC、journal HTML/PDF、supplement
- Rfam、RNAcentral、NCBI BLAST 或其他 sequence/domain database
- lab/publication pages and thesis repositories（仅限科学 provenance）

每条证据必须记录：

- source
- source URL 或本地 artifact path
- retrieved date 或 artifact generation date
- claim
- evidence strength：`direct_evidence`、`derived_inference`、`hypothesis`、`negative_finding`
- caveat

负结果必须记录：

- exact sequence 未命中
- BLAST/RNAcentral/Rfam 未命中或超时
- PDB ID 模糊命中但 molecule class/chain/state 不匹配
- source-family 候选未找到 exact label 或 full sequence

### 阶段 4：PDB/EMDB sanity gate

任何结构候选进入模板表前必须验证：

- title
- molecule class
- organism/source construct
- chain type and length
- chain composition
- method/resolution/map quality
- state label
- primary citation topic
- ligand/exon/substrate/ion context（如相关）

拒绝条件：

- 只有 PDB ID 或搜索排名相似。
- molecule class 错误。
- organism/family/state 与 target 不相关。
- chain length 或 composition 与 target 矛盾且无合理解释。
- primary citation topic 与 target biological system 无关。

### 阶段 5：模板角色分层

统一使用以下角色：

- `global_scaffold_template`
- `state_auxiliary_template`
- `local_motif_template`
- `catalytic_core_template`
- `protein_or_RNP_auxiliary`
- `remote_mechanistic_analog`
- `reject`

Tier 规则沿用 `framework/SCORING_RUBRIC.md`：

- Tier 0：exact or near-exact public template。
- Tier 1：same system/scaffold，但 state 或 construct 不完全一致。
- Tier 2：local motif、same subtype、domain/catalytic-core 级别模板。
- Tier 3：remote mechanistic analog，只能辅助解释。
- Reject：误导性命中或无建模价值。

关键边界：

- local motif template 不能覆盖 global scaffold。
- state auxiliary template 不能冒充 exact state。
- remote analog 不能作为主模板。

### 阶段 6：建模约束整理

输出文件：`modeling_constraints.md`

内容：

- global scaffold 建议
- state/conformation 辅助信息
- local motif 或 active-site 约束
- secondary structure / tertiary contact / probing evidence
- chain boundary、exon/substrate/ligand/cofactor notes
- 不应使用的模板或约束

R2345 这类弱模板目标允许输出「soft priors」而非 hard template：

- compactness prior
- soft local stems
- possible binding pocket/interface observer
- cofactor axes to watch
- source-family MSA priority

### 阶段 7：最终报告

输出文件：`final_report.md`

必须包含：

- core conclusion
- target metadata
- weak signals
- paired/alt relation
- exact/near-exact templates（如有）
- ranked template table
- literature and figure evidence
- secondary/tertiary constraints
- biological rationale
- modeling strategy
- negative findings and rejected candidates
- uncertainty notes
- references

报告第一段必须说明当前结论级别。例如：

- 「发现 Tier 0 exact-like template」
- 「只发现 same-system state auxiliary」
- 「未发现 direct public template，仅有 source-family context」
- 「当前证据不足，建议按 weak-template target 处理」

## 4. 单体优先与 full mode 的关系

### 默认 quick/full single-agent 模式

Codex 默认按本文阶段顺序执行。

适用情况：

- 单个 CASP target。
- 目标信息有限，但本地资料集中。
- 用户希望快速得到可复核报告。
- 不希望默认调度多代理。

要求：

- 每完成一个阶段都在工作记录中保留 artifact 或 negative finding。
- 如果某阶段没有可用证据，显式写入 `negative_finding`，不得静默跳过。

### 可选 multi-agent full mode

只有在用户明确要求多代理、并行工作或 full mode 时启用。

可用 agent 分工：

- Metadata Agent
- Sequence Agent
- Structure Agent
- Literature Agent
- Secondary Structure Agent
- Biological Rationale Agent
- Ranker Agent
- Report Agent

multi-agent 输出仍必须合并回同一套 evidence contract。子代理报告不能直接视为最终结论，必须经过 ranker/report synthesis。

## 5. Maigret 侧接入设计

`utils/casp_target_maigret.py` 在工作流中作为 optional pre-search adapter。

### 何时使用

- target ID、description 或 clone-like label 在常规数据库中没有直接命中。
- CASP metadata 暗示 `in vitro selected`、lab construct、local label 或 no-template target。
- 需要生成 broad public query pack、exact sequence query、site-specific query 或 username-like public trace。

### 输入

- target ID
- competition
- target type/name
- residues
- stoichiometry
- description
- RNA sequence
- DNA/original-like sequence
- aliases

### 输出进入方式

Maigret 产物进入 `evidence_table.json` 时应使用以下分类：

- query pack：`type = inference` 或 `negative_finding`，取决于是否有结果。
- Maigret account/profile hit：`type = inference`，默认 `evidence_strength = hypothesis`，除非有科学 provenance 交叉验证。
- exact sequence no-hit：`type = negative_finding`。
- generated FASTA：作为 sequence search input artifact，不是生物学证据。

### 禁止事项

- 不得把 Maigret username 命中写成 template。
- 不得用社交/账号线索推断研究者个人信息。
- 不得把 target ID 噪声搜索结果写成 scientific source。

## 6. 回归案例

后续实现和文档更新至少应覆盖 5 个案例。

### R2334 / TaitIntron RNP

代表问题：异常拼写、RNP、alt conformation、无 exact public template。

验收点：

- 保留 `Thermoanerobacter italicus` raw spelling。
- 识别 `TaitIntron` 到 `Ta.it.I1` 的 local/lab nomenclature 路径。
- 不把 group IIC RNP analog 写成 exact template。

### R2336 / P.li Group IIB intron precat

代表问题：paired target、precat/postcat 状态、exon/intron decomposition。

验收点：

- 建立 R2336 与 R2337s0 的 target relation。
- 将 6CHR 识别为 pre-2s / lariat-3prime exon intermediate 方向的关键模板。
- 不把 postcat endpoint 当成 precat 主模板。

### R2337s0 / P.li Group IIB intron postcat

代表问题：chain length、organism、state 同时强匹配。

验收点：

- 识别 4R0D 为 exact-like postcat/lariat template。
- 将 6CIH 作为 postcat cross-check。
- 将 6CHR 降级为 state transition auxiliary。

### R2350 / Tetrahymena C7.2 mutant

代表问题：local motif/lab nomenclature 与 global scaffold 分离。

验收点：

- 将 `C7.2` 分类为 local motif，而不是 global state。
- 使用 7EZ0/7EZ2/7XD6 处理 scaffold/state auxiliary。
- local C7.2 receptor remodeling 与 global ribozyme scaffold 分开报告。

### R2345 / R10C03

代表问题：弱模板、负结果、candidate source-family、功能上下文。

验收点：

- 保留 CASP metadata：R2345、R10C03、64 residues、A1、EM、`in vitro selected`。
- 记录 full RNA/DNA sequence 未发现 direct public hit。
- 记录 BLAST/RNAcentral 等未给出 credible template。
- 将 RSC 2023/Sweeney-Muller 线索写成 candidate source-family context，而不是 direct source confirmation。
- 明确 `C10`、`cluster 10`、`R10C03` 不得无证据合并。
- 将 self-triphosphorylation / cTmp 写成 functional context hypothesis，而不是 confirmed function。

## 7. 后续实施阶段

### Phase 1：整理 skill 工作流入口

修改目标：

- 更新 `SKILL.md`，加入「单体优先」默认执行模型。
- 将 multi-agent prompts 标记为 optional full mode。
- 在 hard rules 中加入 Maigret lead 不得直接升级为 template 的边界。

验收：

- 新读者只看 `SKILL.md` 就能知道默认执行顺序和输出契约。
- 不需要先理解 Maigret 项目历史也能执行一个 target。

### Phase 2：补充 R2345 回归样例

修改目标：

- 在 `examples/` 下增加 R2345 weak-template 案例摘要。
- 明确列出 negative findings、candidate source-family、functional context 和 uncertainty boundary。

验收：

- R2345 案例摘要不得把候选线索写成 source-confirmed 结论。
- 能作为 future regression target 检查过度推断问题。

### Phase 3：统一输出模板

修改目标：

- 扩展 `templates/final_report_template.md`，支持 no-template / weak-template 情况。
- 增加 `modeling_constraints` 的软约束表达。
- 保持现有 schema 兼容。

验收：

- R2350 能输出 ranked template report。
- R2345 能输出 no direct template report。

### Phase 4：最小验证脚本或检查清单

修改目标：

- 优先做文档/JSON artifact 检查，而不是完整 CLI。
- 检查 required sections、evidence strength、negative findings、R2345 boundary keywords。

验收：

- 能快速发现把 hypothesis 写成 direct evidence 的错误。
- 能快速发现 final report 缺少 negative findings 或 uncertainty notes。

## 8. 完成定义

后续把本文落实为具体 skill 更新时，完成标准如下：

- Codex 默认按单体顺序执行，不依赖默认子代理。
- Maigret 只作为 public lead adapter。
- 所有 final report 都记录 negative findings。
- 所有模板候选都通过 PDB/EMDB sanity gate。
- R2345/R10C03 始终保留「expanded context only / not direct confirmation」边界。
- R2334、R2336、R2337s0、R2350、R2345 覆盖 5 类不同检索难点。
