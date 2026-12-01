# CASP Target Template Finder Skill Pack

这是一个用于 **CASP target 辅助信息检索 / 模板发现 / 结构预测约束整理** 的框架与 Skill 文件包。它把我们在 R2334、R2336、R2337s0、R2350 案例中形成的方法论整理成可分发给 Codex agent 的工作规程。

## 核心目标

输入一个 CASP target 的 FASTA 与元数据，系统性寻找：

- 公开 PDB / EMDB / RCSB 模板
- 直接或近缘文献
- 二级结构图、supplement、chemical probing、局部 motif 模型
- alt target / alt loc / paired target 关系
- 异常拼写、状态名、chain length、target name 里的弱信号
- 生物学动机：为什么做这个突变、为什么这个状态值得建模

输出：

- `target_profile.json`
- `ranked_templates.json`
- `modeling_constraints.md`
- `final_report.md` / 可选 `.docx`

## 设计原则

1. **弱信号优先保留**：异常拼写、局部命名、状态词、长度差异、论文图注都可能是关键。
2. **证据与推理分离**：每条结论都要区分 source evidence、derived inference、uncertainty。
3. **模板按用途分类**：exact/global scaffold、state auxiliary、local motif、remote analog 必须分开。
4. **科学公开信息边界**：只检索公开科研资料、结构数据库、论文与补充材料；不做个人隐私画像。
5. **可并发、可复核、可回归测试**：每个 target 的发现过程应能保存为 JSON 与 Markdown。

## 文件结构

```text
casp_template_finder_skill_pack/
├── README.md
├── AGENTS.md
├── docs/
│   ├── DISCUSSION_SUMMARY.md
│   ├── ETHICS_AND_SCOPE.md
│   └── CHECKLIST_FULL.md
├── framework/
│   ├── FRAMEWORK_DESIGN.md
│   ├── DATA_MODEL.md
│   ├── SCORING_RUBRIC.md
│   └── ROADMAP.md
├── skill/
│   ├── SKILL.md
│   ├── checklists/
│   ├── prompts/
│   └── schemas/
├── examples/
│   ├── R2334_TaitIntron/
│   ├── R2336_Pli_precat/
│   ├── R2337s0_Pli_postcat/
│   └── R2350_C7_2/
├── templates/
│   ├── target_profile_template.yaml
│   ├── final_report_template.md
│   └── ranked_templates_template.json
├── configs/
│   └── scoring.yaml
└── scripts/
    ├── query_generator.py
    └── template_scorer.py
```

## 快速使用

### 给 Codex agent 的指令

```text
Use skill/SKILL.md.
For the provided CASP target, run the full checklist.
Spawn subagents for metadata, sequence, structure, literature, secondary structure, biological rationale, ranking, and report synthesis.
Return JSON evidence plus a concise Markdown report.
```

### 本地脚本原型

```bash
python3 -m pip install PyYAML
python3 scripts/query_generator.py examples/R2350_C7_2/R2350_target.yaml
python3 scripts/template_scorer.py examples/R2350_C7_2/R2350_candidates.json
```

## 包含的示例

- **R2334 / TaitIntron RNP**：异常拼写 `Thermoanerobacter`、Ta.it.I1、Robart Lab、group IIC intron RNP。
- **R2336 / P.li Group IIB intron precat**：precat / pre-2s 状态、6CHR、paired target R2337s0。
- **R2337s0 / P.li Group IIB intron postcat**：postcat lariat、4R0D / 6CIH exact-like template。
- **R2350 / Tetrahymena C7.2 mutant**：局部命名线索 C7.2、7EZ0/7EZ2/7XD6、C7.2 motif biology。

## 版本

v0.1 — distilled from exploratory CASP17 target template-finding discussions.
