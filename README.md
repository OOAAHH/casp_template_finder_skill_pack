# CASP Template Finder Skill Pack

用于 CASP target 的公开科学信息检索、模板发现和建模约束整理，重点支持 RNA 与 RNA/protein complexes。交付形式是 **Agent Skill + 三个本地辅助脚本**；检索和证据判断由具备联网能力的 agent 执行。

## 安装与使用

整个仓库是一个 Skill，唯一入口为根目录 [SKILL.md](SKILL.md)。安装时保留整个仓库，不能只复制 `skill/` 子目录。

```bash
git clone https://github.com/OOAAHH/casp_template_finder_skill_pack.git ~/.codex/skills/casp-template-finder
cd ~/.codex/skills/casp-template-finder
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

也可直接在已有 checkout 中使用，无须重复克隆。要求 Python 3.10+；依赖是 PyYAML、jsonschema 及其传递依赖。

给 agent 的指令：

```text
读取本仓库根目录 SKILL.md。
对我提供的 CASP target 按单代理流程完成公开证据检索和模板评估。
把五项结果保存到我指定的目标目录，并运行校验。
```

在线工作需要环境提供网页检索与文件获取能力；比对结论需要实际的比对工具或已有证据。本包不自带数据库检索服务。只有缓存资料时，可以做明确标注的离线回放。Maigret 及其外部适配脚本不属于必需依赖。

## 输入与输出

按 [输入模板](templates/target_profile_template.yaml) 填写 target ID、分子类型、长度、名称、物种、方法及序列。`sequence` 仅放残基，不含 FASTA 标题、gap 或链分隔符；多链分别准备输入，并在报告说明组装关系。文本元数据未知时填 `unknown`，序列和长度必须一致。

固定输出五项：

- `target_profile.json`
- `evidence_table.json`：证据条目的 JSON 数组
- `ranked_templates.json`：允许空候选列表，须在报告说明负结果与不确定性
- `modeling_constraints.md`
- `final_report.md`

Schema 位于 [skill/schemas/](skill/schemas/)，报告模板位于 [templates/](templates/)。区分直接证据、推导、假设与负结果；模板按全局骨架、状态辅助、局部 motif 等用途分类。只使用公开科研信息。

## 本地脚本

从仓库根目录、已激活的虚拟环境运行：

```bash
python scripts/validate_artifacts.py --target examples/R2350_C7_2/R2350_target.yaml
python scripts/query_generator.py examples/R2350_C7_2/R2350_target.yaml
python scripts/template_scorer.py examples/R2350_C7_2/R2350_candidates.json
python scripts/validate_artifacts.py --outputs examples/R2350_C7_2/outputs
python scripts/validate_artifacts.py --outputs examples/R2345_R10C03/outputs
python -m unittest discover -s tests -v
```

- `query_generator.py` 生成 query 草稿，包括配对 target；不执行联网搜索。
- `template_scorer.py` 保留历史名称，只按已有 confidence 排序显示，保留给定 tier/role；不计算证据得分，也不读取 `configs/scoring.yaml`。
- `validate_artifacts.py` 检查输入/输出 Schema、序列长度与字符、输出 target ID 一致性和五项非空文件。退出码 0 表示通过，1 表示数据错误，2 表示命令用法错误。它不证明科学结论或检索完整性。

## 示例与参考

更多 CASP17 案例与检索证据见配套结果仓库 [casp_target_maigret](https://github.com/OOAAHH/casp_target_maigret)，其中保存了候选模板、序列比较、文献溯源、建模约束和检索负结果。未找到精确模板的案例也保留了有价值的线索、排除依据和待解决问题，可从该仓库 README 按 target 或科研问题导航。

- [R2350 / C7.2](examples/R2350_C7_2/outputs/final_report.md)：全局骨架与局部 motif 重建分开。
- [R2345 / R10C03](examples/R2345_R10C03/outputs/final_report.md)：只有来源假设时保留空排名。
- [R2334](examples/R2334_TaitIntron/R2334_summary.md)、[R2336](examples/R2336_Pli_precat/R2336_summary.md)、[R2337s0](examples/R2337s0_Pli_postcat/R2337s0_summary.md)：历史方法总结。
- [检查清单](skill/checklists/)、[评分准则](framework/SCORING_RUBRIC.md)、[整合设计](docs/CODEX_SKILL_WORKFLOW_INTEGRATION_DESIGN.md)。

R2350、R2345 的五文件样例是已有证据的离线回放，用于检查交付格式和判断边界，不代表本次重新检索。未来 CLI、数据库适配器等设计见 `framework/`，尚未实现。
