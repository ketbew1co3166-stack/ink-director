# 水墨动画导演 · Ink Director

创作者 **navace**　·　免费开源　·　v1.1.0

[下载最新版 ZIP](https://github.com/ketbew1co3166-stack/ink-director/archive/refs/heads/main.zip)　·　[English](README.en.md)　·　[试读打戏](examples/tide.txt)　·　[试读叙事](examples/lantern-1.txt)　·　[MIT](LICENSE)

**把「这一枪要有翻天覆海的劲」写成镜头能拍出来的中文提示词。**

![《一绫翻海》参考原画。红绫从左侧卷起，青浪压向枪戟相撞的一点。](references/tidal-ink.png)

> 哪吒反腕挑起枪尖。枪锋下的一线纸白从脚边直走天际，带着整片孔雀青的海倒卷过来。视点随这一笔翻过潮头，城楼双旗一瞬挂在天顶。

Ink Director 是一套免费开源的 **Codex 技能**。给它一个场景、一张首图，或一段需要返修的提示词，它会帮你安排动作、环境、镜头与声音，写成可复制到可灵等视频工具里的中文文本。默认偏好二维手绘水墨、45 秒、横屏 16:9。你可以改时长、画幅、风格和节奏。

技能本身不连接视频平台，也不消耗视频生成额度。使用的助手及视频服务可能另行收费。这里展示的是 AI 辅助创作的静态风格参考图，实际生成效果取决于模型、素材和设置。

## 先试一句

安装后，在 Codex 里发送下面这段话。暂时不安装也可以直接复制[完整的 15 秒示例](examples/tide.txt)到你的视频工具里试拍。

```text
$ink-director 写一段15秒的哪吒战敖丙。地点在陈塘关靠东海的石堤上。
敖丙要在接枪的动作里连续变成白龙。留住城楼和两面旗，让我看清龙有多大。
最后哪吒一枪把整片海挑起来。只给能粘贴的视频提示词。
```

也可以让它只改一个问题。

```text
$ink-director 精修下面的稿子。两个人每打一下就站着等，帮我把回手写成反击。
保留原来的雨夜、塔灯、人物造型和结尾。总长仍为30秒。
```

## 它会改哪些地方

| 看成片时发现 | 写进提示词的具体变化 |
| --- | --- |
| 一到重击就慢下来 | 枪头弹开，枪尾已从肘下抽回。重量留给远处迟来的浪墙 |
| 角色突然变大 | 同一棵松树从齐肩降到脚踝，让身形和兵器连续长大 |
| 特效盖住动作 | 把最亮的颜色留给交点，残影沿运动方向散开，保住眼神和手势 |
| 场景很美，却跟剧情没关系 | 宝扇未开，两盏灯的火苗已经向扇心倾斜。假扇掠过时灯焰纹丝不动 |
| 分集时画面接不上 | 前集到水滴将落的一刻，后集从这滴水打破倒影开始 |

## 安装

有 Git 时，选择对应终端执行一条命令。此命令会把仓库克隆到个人技能目录。若已经有同名技能，请先确认是否保留原版，避免重复安装。

**Windows PowerShell**

```powershell
git clone https://github.com/ketbew1co3166-stack/ink-director.git "$HOME/.agents/skills/ink-director"
```

**macOS / Linux**

```sh
git clone https://github.com/ketbew1co3166-stack/ink-director.git "$HOME/.agents/skills/ink-director"
```

也可点 **Code → Download ZIP**，解压，将包含 `SKILL.md` 的目录改名为 `ink-director`，放入个人目录的 `.agents/skills/` 下。检查最终路径为 `~/.agents/skills/ink-director/SKILL.md`。在 Codex 输入 `$ink-director` 试用。目录规则见 [Codex 技能文档](https://developers.openai.com/codex/skills/)。

## 让环境讲故事

![《借一场雨》参考原画。水滴悬在悟空指尖，缺口碗之外的群山正在燃烧。](references/last-drop.png)

一场戏也可以只围着一滴水展开。先让火灰落进干碗，等故事结束，回到同一只碗，让雨水把灰洇开。构图相同，观众看到的意义已经变了。

[《过江灯》上篇](examples/lantern-1.txt) 和 [下篇](examples/lantern-2.txt) 是两段各 12 秒的完整示例。上篇结束在纸船尖的水滴将落未落之时，下篇从同一机位续上。若工具支持首尾帧，给两段使用同一张交接图，再把风向和声音接过去。

## 让法术落到人物身上

扇风从左往右扫，先扯直红穗，接着掀翻整片竹海。镜头贴地逆风抢回来，悟空两靴之间，一滴露水安稳地挂在叶尖。观众从这里看出定风丹起了作用。

[元素、运镜与余波](references/effects.md) 用火、风、冰水、雷的例子讲受光、反应和收势。[衔接与修订](references/continuity.md) 加入了画外音、变声与接话的写法。

## 检查时间和字数

可选脚本只使用 Python 3 标准库。进入仓库根目录后运行以下命令，Windows 也可用 `py` 替换 `python`。

```sh
python scripts/check_prompt.py --seconds 15 examples/tide.txt
python scripts/check_prompt.py --seconds 12 examples/lantern-1.txt examples/lantern-2.txt
```

每个 UTF-8 文件写一集，时间段用 `0–4秒` 这样的行首标记。指定 `--seconds` 检查漏段、重叠与结尾，指定 `--limit 1500` 检查含内部空白的字符数。1500 是示例值。脚本检查文本，无法判断成片是否真的做完了每个动作。

## 参与改进

欢迎提交 Issue 或 Pull Request。请附上你可以公开的最小提示词片段、目标时长、出问题的时刻、预期与实际差别。尤其欢迎方言对白、安静的文戏、不同画幅和新的镜头衔接案例。请先移除账号、密钥和私人素材。

从 [技能入口](SKILL.md) 进入，按需阅读 [动作与斗法](references/action.md)、[环境与叙事](references/story.md) 和 [衔接与修订](references/continuity.md)。

项目采用 [MIT 许可](LICENSE)。欢迎使用、修改与分享，分发时请保留许可声明。
