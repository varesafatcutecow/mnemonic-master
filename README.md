<div align="center">

# 助记大 Skill · mnemonic-master

> *「不管真实词源，能记住拼写和意思，怎么拆都行。」*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-blueviolet)](SKILL.md)
[![skills.sh](https://img.shields.io/badge/skills.sh-Compatible-green)](https://skills.sh)

<br>

**用中文谐音 + 具象画面 + 自定义拆分记英语单词，再用 SM-2 间隔重复帮你别忘了。支持八国语言。**

<br>

把乔伯伯式的“一秒钟记个单词”拆词思路和间隔重复调度整合成一个 Agent Skill。<br>
不是只讲段子，是生成助记 + 安排复习 + 连续忘词就提醒你重做。

[看效果](#效果示例) · [在哪里可以用](#在哪里可以用) · [安装](#安装) · [八国语言版本](#八国语言版本) · [它整合了什么](#它整合了什么) · [诚实边界](#诚实边界)

</div>

---

## 效果示例

```
用户  ❯ 背单词 revolution

助记  ❯ **单词**：revolution /ˌrevəˈluːʃn/
        **拆分**：re（惹）+ vo（我）+ lution（鲁迅）〔谐音〕
        **画面**：我在巷口惹了鲁迅，他气得拍桌闹革命 → 革命，巨变
        **词义**：n. 革命；巨变
        **搭配/例句**：a technological revolution 技术革命；The Internet caused a revolution in communication. 互联网引发了传播方式的革命。
        **形近/家族**：revolve v. 旋转；revolt n./v. 反抗（区分：revolt 末尾是 t）
        **一句话钩子**：惹我鲁迅就革命
        **复习**：已入库，下次复习 2026-12-21
```

```
用户  ❯ 复习

助记  ❯ revolution /ˌrevəˈluːʃn/
        先别翻答案：它是什么意思？

用户  ❯ 认识

助记  ❯ ✅ 正确：n. 革命；巨变
        re（惹）+ vo（我）+ lution（鲁迅）→ 惹我鲁迅 → 革命
        下次复习：2026-12-26
```

这不是词源课。谐音只是记忆钩子，音标和发音才是准的。

---

## 在哪里可以用

本 Skill 是标准的 Agent Skill（`SKILL.md` + 脚本 + references），支持 skills.sh 兼容的 AI 工具：

| 平台 | | 平台 | | 平台 |
|------|---|------|---|------|
| Claude Code | | Codex | | Cursor |
| GitHub Copilot | | Gemini CLI | | OpenCode |
| Cline | | Windsurf | | Trae |
| Goose | | Roo Code | | Kiro CLI |

只要工具能读取 `SKILL.md` 并执行本地 Python 脚本，就能用。

---

## 安装

### 方式一：一键安装（推荐）

需要 Node.js（自带 `npx`）。在终端运行：

```bash
npx skills add varesafatcutecow/mnemonic-master
```

也可以显式指定 skill：

```bash
npx skills add https://github.com/varesafatcutecow/mnemonic-master --skill mnemonic-master
```

### 方式二：手动安装

1. `git clone https://github.com/varesafatcutecow/mnemonic-master` 或下载仓库 zip
2. 把整个目录放到你的 skills 目录（如 `~/.claude/skills/mnemonic-master`、`.codex/skills/mnemonic-master`）
3. 保持 `SKILL.md` 在目录根部

要求：Python 3（只用标准库，无第三方依赖）。

---

## 使用

安装后直接说：

```
> 背单词 revolution
> 记单词 manic
> 复习
> 认识 / 模糊 / 不认识
> 重做助记
> 统计
```

脚本也可以单独运行：

```bash
python3 scripts/review.py add --word revolution --meaning "n. 革命；巨变" --ipa "/ˌrevəˈluːʃn/" --mnemonic "..."
python3 scripts/review.py due
python3 scripts/review.py grade --id revolution --result known   # known / fuzzy / unknown、认识 / 模糊 / 不认识，或八国语言对应词
python3 scripts/review.py update --id revolution --mnemonic "..."
python3 scripts/review.py stats
```

词库默认写到当前目录的 `助记词库.json`，可用 `--library <路径>` 指定；已加入 `.gitignore`。

---

## 八国语言版本

| 语言 | 参考文件 | 触发示例 |
|---|---|---|
| 中文 | `references/langs/zh.md` | 背单词 revolution |
| English | `references/langs/en.md` | memorize "candid" |
| 日本語 | `references/langs/ja.md` | 「ambition」を覚えたい |
| 한국어 | `references/langs/ko.md` | "ambition" 외우기 |
| Français | `references/langs/fr.md` | mémoriser « chair » |
| Deutsch | `references/langs/de.md` | "garden" merken |
| Español | `references/langs/es.md` | memorizar "carpet" |
| Русский | `references/langs/ru.md` | выучить слово "pension" |

每种语言的锚点来源、输出字段名和评分回复词都在对应文件里；用户语言不在表内时按 English 处理。评分脚本也接受这八种语言的回复词（比如 `覚えた / うろ覚え / 忘れた`、`기억남 / 가물가물 / 모름`、`je sais / flou / oublié`）。

---

## 它整合了什么

| 层 | 做法 | 来源 |
|---|---|---|
| **生成层** | 关键词助记法：拼写锚点 → 谐音/画面 → 词义；锚点 1–3 个；四项 0–2 分自评，低于 6 分重做 | Atkinson (1975)；WordCultivator；word-image-mnemonic |
| **调度层** | SM-2：认识 / 模糊 / 不认识 → q=4 / 3 / 1；1 天 → 6 天 → 间隔 × EF；EF 下限 1.3 | SuperMemo 2 |
| **防卡死** | 同一张卡连续 3 次不认识 → leech 提醒 → 用 `update` 换脑洞，而不是继续缩间隔 | word-image-mnemonic 的复习流程 |
| **词库** | 本地 JSON，可全文查看；不进 git | 自写 `scripts/review.py` |

为什么把这两层拼在一起：关键词助记对即时回忆帮助大，但延迟保持可能掉得快；更稳的组合是“助记 + 主动回忆 + 间隔重复”。推导见 `references/method.md` 和 `references/algorithm.md`。

---

## 仓库结构

```
mnenonic-master/
├── SKILL.md                  # 触发词、学习/复习流程、生成规则、边界
├── README.md                 # 本文件
├── scripts/
│   └── review.py             # SM-2 调度 + JSON 词库（Python 3 标准库）
├── references/
│   ├── languages.md          # 八国语言路由表
│   ├── langs/                # 八国语言规则与示例（zh/en/ja/ko/fr/de/es/ru）
│   ├── method.md             # 助记方法：锚点、场景公式、质量评分、常见失败
│   ├── algorithm.md          # SM-2 公式、评分映射、leech、FSRS/HLR 简介
│   └── sources.md            # 论文与开源项目来源
├── VERSION
└── LICENSE
```

---

## 诚实边界

**这个 Skill 能做的：**
- 给英文单词生成“谐音 + 画面 + 拆分”的助记，支持八种语言回复
- 按 SM-2 安排到期复习，记录认识 / 模糊 / 不认识
- 连续忘词时提醒重做助记，而不是无限缩间隔

**做不到的：**

| 维度 | 说明 |
|---|---|
| 发音教学 | 谐音跟真实读音对不上，发音以音标/音频为准 |
| 词源研究 | 允许“非词源切割”，助记不是词源 |
| 云同步 | 词库是本地 JSON，没有账号和同步 |
| FSRS | 目前只实现 SM-2；FSRS 需要足够复习历史后调参才有意义 |
| 0.0.1-beta | 个人自用整合版，脚本跑过流程测试，尚未经过大规模使用验证 |

---

## 关于作者

GitHub：[@varesafatcutecow](https://github.com/varesafatcutecow)

参考论文、算法与借鉴思路的开源项目见 [`references/sources.md`](references/sources.md)。

---

## 许可证

MIT — 随便用，随便改。

<div align="center">

**谐音** 帮你记住拼写和词义。<br>
**助记大 Skill** 按记忆曲线把它们留得更久。<br><br>

MIT License © [varesafatcutecow](https://github.com/varesafatcutecow)

</div>
