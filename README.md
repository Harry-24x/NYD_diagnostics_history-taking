# NYD_diagnostics_history-taking

南京医科大学本科诊断学 SP 模拟问诊训练 Skill（v1.2.2）。项目名保留指定拼写；内部标识 `nyd-diagnostics-history-taking` 符合 [Agent Skills 格式规范](https://agentskills.io/specification)。独立项目，非学校官方发布。

## 使用
将 `nyd-diagnostics-history-taking/` 整个目录放入支持 Agent Skills 的工具所识别的技能目录（位置依工具而定），或在普通聊天中提供 `SKILL.md` 及 references 文件并要求遵循。无需 API 密钥、联网或第三方依赖；可选 Python 3 计分校验。

调用示例：
- 使用 NYD_diagnostics_history-taking，随机生成一站，开始10分钟SP考试，不要提前告诉我诊断。
- 我是考生，你是SP，结束后按原评分表逐项打分。
- 生成一段消化系统的SP病人脚本。
- 你同时扮演医生和患者，慢速示范完整问诊。
- 对以下问诊记录进行评分，并指出实际遗漏与选问扩展。

## 文件
```
nyd-diagnostics-history-taking/
├── SKILL.md                      # 核心状态机和评分原则
├── references/
│   ├── rubric.md                 # 100分29项原表及模拟裁量
│   ├── case-generation.md        # 病例卡、生成和一致性原则
│   ├── symptom-checklist.md      # 主诉专项追问
│   ├── interview-script.md       # 通用话术与系统回顾
│   ├── sp-disclosure-protocol.md # 逐轮信息释放与泄露纠错
│   └── minimal-replies.md        # 自然简答模板与三门校验
├── scripts/check_scores.py       # 可选数值校验
└── tests/
    ├── scenarios.md              # 58项行为验收场景
    └── test_scores.py            # 自动计分测试
```

## v1.2.2 更新
简答不等于电报式短语。使用自然完整的患者口语，明确已问阳性及重要相关阴性，其他重复阴性合并；不泄露、不漏答。新增4项行为验收场景（累计58项）。

## v1.2.1 更新
明确SP三项并列硬要求：不多答、不漏答、简洁答。将原双门细化为范围、覆盖、表达三门，增加4项复合问句与双向核对验收用例；简答不能省略已问内容。

## v1.2.0 更新
针对第6、7站重复泄露、过长回答、核实复述、系统回顾矛盾与绝经时间错误，新增位于核心Skill首部的盲考硬规则、最小答复模板、先选字段再生成及范围/表达双门校验。补充预设诊断锁定、18项新增行为用例（累计50项），保留原评分表及泄露免扣。当前是模型提示约束，不是语音运行时的程序拦截器。

## v1.1.0 更新
第5站模拟暴露了起病时间回答夹带病情演变与寒战的问题。本版采用症状×属性×时间范围的信息释放协议，加入元指令纠错、污染证据免扣处理、跨模块阳性症状评分核对以及16项新增行为用例。仍以原29项100分表评分，不增加学校评分项。详见 [CHANGELOG.md](CHANGELOG.md)。

## 验证
从项目根目录运行：
```
python -m unittest discover -s nyd-diagnostics-history-taking/tests -v
```
行为用例需要在实际目标模型人工验收。文字考试不能直接评价衣冠、实际打断或真实用时，评分会标注。评分表原始文件未打包；附有项目和分值的转写，附加追问及裁量均非官方细则。案例均虚构，仅供学习，不用于实际诊疗。
