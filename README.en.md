# Ink Director · 水墨动画导演

Created by **navace** · Free and open source · v1.1.0

[Download the latest ZIP](https://github.com/ketbew1co3166-stack/ink-director/archive/refs/heads/main.zip) · [中文主页](README.md) · [Action example](examples/tide.txt) · [MIT](LICENSE)

**A Codex skill that turns a story beat into a Chinese video prompt for hand-drawn ink animation.** Start with a scene, a keyframe or a draft. Ink Director writes a prompt you can paste into Kling or another video tool. The examples and default output are in Chinese.

![Two weapons meet between a vermilion ribbon and a crest of turquoise ink](references/tidal-ink.png)

A heavy hit can land quickly. Let the spear rebound into the next move, then show the distant sea wall breaking a beat later. The skill uses details like these to give action weight, keep a transformation readable and let the environment carry a story.

## Try it

[Read a complete 15-second example](examples/tide.txt) without installing anything. To use the skill in Codex, clone this repository into your [personal skills directory](https://developers.openai.com/codex/skills/). This command works in PowerShell and common Unix shells.

```sh
git clone https://github.com/ketbew1co3166-stack/ink-director.git "$HOME/.agents/skills/ink-director"
```

Alternatively, download the ZIP and place its unpacked contents at `~/.agents/skills/ink-director/` with `SKILL.md` directly inside. Keep only one active copy with this name. Then try this request in Codex.

```text
$ink-director Write a 15-second Chinese video prompt. Two fighters clash on a sea wall.
One transforms into a white dragon as he parries. Keep two flags in view to show his scale.
End with a spear stroke that rolls the whole sea overhead. Return only the prompt.
```

The default is 45 seconds, 16:9 and hand-drawn ink animation. Specify any other timing, framing or style you need. The skill writes text locally within your assistant workflow and makes no calls to video services. Your assistant and video provider may charge for their services. The included AI-assisted illustrations are visual references, not rendered video frames.

## A story in two shots

[Part one](examples/lantern-1.txt) leaves a drop hanging from the bow of a paper boat. [Part two](examples/lantern-2.txt) opens as it hits the lantern's reflection. Reuse the same boundary image if your tool supports it. Keep the wind and sound moving in the same direction.

## Make the force visible

A gust snaps a red tassel taut and rolls across a bamboo forest. At the Monkey King’s feet, a single dewdrop stays on its leaf. That small detail shows his spell worked.

The [effects guide](references/effects.md) covers light, motion, scale and the aftermath of a strike. The [continuity guide](references/continuity.md) covers offscreen voices and speaker changes. Both guides are in Chinese.

## Optional timeline check

From the repository root, run the standard-library Python 3 helper on UTF-8 files. Write one episode per file. Start timed paragraphs with labels such as `0–4秒`.

```sh
python scripts/check_prompt.py --seconds 15 examples/tide.txt
python scripts/check_prompt.py --seconds 12 examples/lantern-1.txt examples/lantern-2.txt
```

The helper reports timeline gaps, overlapping ranges and incorrect end times. Add `--limit 1500` for a character budget including internal whitespace. These checks apply to the written prompt. Motion and timing still depend on the generation model.

## Contribute

Issues and pull requests are welcome. Include a short shareable prompt, the timestamp, what you expected and what happened. Omit private footage, account details and credentials. See [SKILL.md](SKILL.md) for the writing workflow.

Released under the [MIT License](LICENSE).
