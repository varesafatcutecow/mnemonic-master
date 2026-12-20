# 助记大 Skill · mnemonic-master

> 当前版本：**0.0.1-beta**

用中文谐音 + 具象画面 + 自定义拆分记英语单词，并用 SM-2 间隔重复安排复习的 Agent Skill。

## 它能做什么

- **生成层（关键词助记法）**：给一个英文单词，输出「音标 → 拆成 1–3 个锚点 → 谐音/联想 + 具象画面 → 落到词义」的助记。
  - 锚点优先级：熟词 ＞ 音块 ＞ 增删字母 ＞ 近音 ＞ 字母形状
  - 近音、近形、联想必须标注；不冒充词源；必须给音标
  - 交付前四项质量自评（拼写覆盖 / 画面强度 / 词义落点 / 抗串扰），低于 6 分重做
- **调度层（SM-2 间隔重复）**：`认识 / 模糊 / 不认识` 三档评分（q=4/3/1），自动算下次复习日期
- **防卡死**：同一张卡连续 3 次不认识 → leech 提醒 → 重做助记，而不是一直缩间隔
- **本地词库**：默认写到当前目录的 `助记词库.json`（`--library` 可指定），已加入 `.gitignore`

## 安装

把本仓库放到你的 Agent skills 目录（如 `~/.claude/skills/mnemonic-master` 或 `~/.codex/skills/mnemonic-master`），保持 `SKILL.md` 在目录根部即可。

也可以直接下载仓库 zip 解压到 skills 目录。

要求：Python 3（仅标准库，无第三方依赖）。

## 使用

安装后直接说：

- `背单词 revolution` / `记单词 manic`
- `复习`
- `认识` / `模糊` / `不认识`
- `重做助记`
- `统计`

脚本也可以单独运行：

```bash
python3 scripts/review.py add --word revolution --meaning "n. 革命；巨变" --ipa "/ˌrevəˈluːʃn/" --mnemonic "..."
python3 scripts/review.py due
python3 scripts/review.py grade --id revolution --result known   # known / fuzzy / unknown 或 认识 / 模糊 / 不认识
python3 scripts/review.py update --id revolution --mnemonic "..."
python3 scripts/review.py stats
```

## 目录结构

```
mnenonic-master/
├── SKILL.md                  # 触发词、学习/复习流程、生成规则、红线
├── scripts/
│   └── review.py             # SM-2 调度 + JSON 词库（Python 3 标准库）
├── references/
│   ├── method.md             # 助记方法：锚点、场景公式、质量评分、常见失败
│   ├── algorithm.md          # SM-2 公式、评分映射、leech、FSRS/HLR 简介
│   └── sources.md            # 论文与开源项目来源
├── VERSION
├── LICENSE
└── README.md
```

## 已知限制

- 只实现 SM-2，没有实现 FSRS；FSRS 需要足够复习历史后调参才有意义。
- 谐音只帮助记拼写和词义，**发音以音标/音频为准**。
- 0.0.1-beta：个人自用整合版，欢迎提 Issue。
