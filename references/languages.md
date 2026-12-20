# 八国语言路由表

| 语言 | 代码 | 参考文件 | 触发示例 |
|---|---|---|---|
| 中文 | `zh` | `langs/zh.md` | 背单词 revolution |
| English | `en` | `langs/en.md` | memorize "candid" |
| 日本語 | `ja` | `langs/ja.md` | 「ambition」を覚えたい |
| 한국어 | `ko` | `langs/ko.md` | "ambition" 외우기 |
| Français | `fr` | `langs/fr.md` | mémoriser « chair » |
| Deutsch | `de` | `langs/de.md` | "garden" merken |
| Español | `es` | `langs/es.md` | memorizar "carpet" |
| Русский | `ru` | `langs/ru.md` | выучить слово "pension" |

用法：先判断用户使用的语言 → 读对应 `langs/<代码>.md` → 用该语言回复。字段名和评分回复词以该文件为准。用户语言不在表内时按 English（`en`）处理。
