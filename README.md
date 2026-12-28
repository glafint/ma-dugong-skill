# 马督工skill

一个中文问答与评论写作 Skill。适合写知乎式短答、改稿、讨论时事，也适合在读者补充条件后重新判断。

> **问**　古人要是有了搜索引擎，写地方志能省多少事？
>
> **答**　先得有个古人把地方志写出来。

这是一则[原创示范](ma-dugong/references/examples.md)。本项目独立整理，生成内容不代表任冲昊本人或《睡前消息》节目组的观点。

## 安装与使用

1. 下载 [ma-dugong.zip](ma-dugong.zip)，解压后保留完整的 `ma-dugong` 文件夹。也可以直接使用仓库中的 [ma-dugong](ma-dugong/) 目录。
2. 将该文件夹复制到 Codex 的用户技能目录 `$CODEX_HOME/skills/`，默认路径为 `~/.codex/skills/`。确认目录结构为 `ma-dugong/SKILL.md`，避免多嵌套一层。
3. 在新对话里输入下面任意一句。要结束连续模式，直接说“退出”。

```text
$ma-dugong 工厂说 AI 每天能给工程师省一小时，月底会少加班吗？
$ma-dugong 假设今天是 2024 年 12 月 25 日，怎么看中吉乌铁路计划在 27 日开工？
$ma-dugong 接下来用这种风格和我对话，直到我要求退出。
```

只能填写文本指令时，可复制 [GPT 对话指令](GPT-instructions.txt)。纯文本版不自带索引检索。

## 内容与方法

- [写作指令](ma-dugong/SKILL.md) 说明如何选取论据、组织段落、回应追问和检查事实。
- [七年对照](ma-dugong/references/evidence.md) 比较同一话题在不同时间、不同提问下的答法，附部分事件的核时来源。
- [题目索引](ma-dugong/references/index.csv) 收录 2,189 个不同的回答 ID 对应的题面、时间、原帖链接与文本特征，不含回答全文。
- [时段统计](periods.csv) 汇总各年度和有记录的月份。短答为 1 至 80 字符，中答为 81 至 400 字符，长答超过 400 字符。

数据来自 [马前卒official 的知乎回答](https://www.zhihu.com/people/shui-qian-xiao-xi/answers) 的一次导出。文件头记录主页显示 2,648 条，实际导出 2,189 条。去除图片、链接和块引文等标记后，2,045 条留有可计文字。未对图片做文字识别，未逐篇核实全部新闻背景。索引中的同词题和相邻题可作查找线索，不能据此判断因果或作者立场。

## 离线查找

在仓库根目录使用 Python 3.8 或更新版本，仅依赖标准库。

```shell
python -X utf8 ma-dugong/scripts/find.py "铁路 轨距" --until 2024-12-25
python -X utf8 ma-dugong/scripts/find.py --id 1012
```

日期筛选包含当天，并排除已知在截止日后更新的记录。同日事件仍需核对具体时刻。脚本读取本地索引，不访问网络。
