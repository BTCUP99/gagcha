# 代理工作约定

本仓库由 Codex 和 Claude Code 分工维护。在这里工作前先读这一页。

## 分工

- **Codex：** 做图，也可以修改技能文件，比如新增动作、风格、模板或分类。
- **Claude Code：** 审查改动，负责提交、PR、版本号、更新记录和发布。
- **用户：** 决定内容和外观，并在想发版时告诉 Claude Code。

## Codex 不要做这些

除非用户在当前对话里明确要求：

- 不要 `git commit`、`git push`、`git tag`，不要创建 PR 或 Release。
- 不要修改 `skills/gagcha/SKILL.md` 里的版本号和 `CHANGELOG.md`。

改完把文件留在工作目录里，不用提交，告诉用户改了哪些文件就行。

## Claude Code 的自主范围

用户在 2026-12-15 定下了下面三级规则，对本仓库和主页仓库 `BTCUP99/BTCUP99` 都适用。拿不准属于哪一级时，按更高的一级处理。

| 级别 | 什么改动 | 怎么处理 |
|---|---|---|
| **A. 直接做，做完汇报** | 修文档、改错的数字和链接、修测试和 CI、刷新数据，以及用户已经确认过效果的改动的收尾提交 | 自检通过就合并或推送，再告诉用户改了什么、附上链接 |
| **B. 先给用户看效果** | 主页和 README 的外观、新 GIF 和样片、`SKILL.md` 的行为规则、新的内容类别 | 推临时分支，在 GitHub 上实际渲染、截图给用户看，用户点头才合并 |
| **C. 用户明确说了才做** | 发版（版本号、标签、Release）、删除不能重新生成的东西、改仓库设置或可见性、强制推送 | 只提建议 |

每次收尾：

1. 运行下一节的三项检查。
2. 用户能感知到的改动，记进 `CHANGELOG.md` 的 `[Unreleased]`。
3. 本仓库：开 PR，等 CI 通过，squash 合并，删掉分支，同步本地 `main`。
4. 主页仓库：先推临时分支，浅色和深色主题各看一遍，再合进 `main`，删掉分支，最后看一次线上主页。
5. 汇报：改了什么、链接在哪、还有什么没做。

## 新增内容后

在项目根目录运行：

```sh
python3 skills/gagcha/scripts/action.py --check
python3 tools/build_catalog.py
python3 -m unittest discover -s tests
```

字段含义和内容要求见 [CONTRIBUTING.md](CONTRIBUTING.md)。`CATALOG.md` 由脚本生成，不要手动修改。

## 文件放哪

- 生成的图和 GIF 放 `output/`，这个目录不会上传。
- 想展示到 README 的样片，告诉用户由 Claude Code 处理，不要自己移进 `examples/`。

## GitHub 主页的 GIF

用户的 GitHub 主页（仓库 `BTCUP99/BTCUP99`）给每个原创项目一张卡片：上面是名片条，下面是 GIF，最下面一排按钮，项目之间用分割线隔开。Codex 只负责做 GIF；名片条、按钮、README 和推送由 Claude Code 处理，完整约定见该仓库的 [MAINTAINING.md](https://github.com/BTCUP99/BTCUP99/blob/main/MAINTAINING.md)。

给主页做 GIF 时：

- 尺寸 1000 × 240，循环播放，约 4 秒、24–40 帧，单张不超过 2 MB。
- 深色背景，从 `#0b0f17` 斜向过渡到 `#151b2b`，用项目主色点缀。
- 左边约 320px 宽，放一到两行大字标语和一行小字；右边放动画。不写项目名，名片条上已经有了。
- 前 1 秒内就要动起来，末帧能接回首帧。
- 不用 X、Grok、xAI、OpenAI 等的官方 logo。
- 成品放 `output/profile/gif-<项目>.gif`。新版要覆盖旧版时，先把旧版改名备份。

## 不要丢掉的规则

修改 `SKILL.md` 时，保留这些规则：内容边界、没说数量时问 6 款还是 9 款、不停在静态图、不要求安装第三方插件。`tests/test_skill_rules.py` 会检查它们。测试失败时修改内容，不要改测试。
