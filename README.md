# 把这一年，做成一个可以慢慢翻的网站

**[下载年度总结模板 · ZIP](https://github.com/jiangjiax/year-in-review/releases/latest/download/year-in-review.zip)**　·　[鲤哥 builder 的小红书](https://www.xiaohongshu.com/user/profile/621120b200000000100083d8)　·　[B 站](https://space.bilibili.com/9075630)

同一份回忆，做成两种模样。两套模板都带动画、配乐和音效。

- **一堆珠子**　滚动页面，看 9,060 颗珠子聚成不同的图案。
- **冬日来信**　一针一针织出年度关键词，拆开礼盒，给明年留一封信。

## 用 ZCode 做一份自己的

1. 下载并解压，用 ZCode 打开能看见 `SKILL.md` 的文件夹。
2. 把下面这段话发给它，回答几个问题。
3. 打开生成的两个文件夹里的 `index.html`，点一下页面开启声音。

> 请先读这个项目里的 SKILL.md，用 year-in-review Skill 帮我做一个个人年度总结网站。先采访我，问问我这一年做过的事、说过的话，还有没完成的心愿。只用我确认可以公开的内容。珠子和毛衣两版都做，保留原来的动画、音乐和音效。

## 先用示例试试

需要 Python 3.9 或更高版本。进入解压后的目录运行以下命令，示例人物和故事均为虚构。

```sh
python3 scripts/build.py references/example.json my-year --theme both
```

用支持 WebGL 2 的浏览器打开 `my-year/beads/index.html` 或 `my-year/winter/index.html`。想自己填数据，可以看[填写说明](references/fields.md)。

分享前请检查网页中的姓名、数字和对话。只分享检查过的成品目录，原始记录留在本地。模板中的珠子数量固定，和你的实际消息数无关。

[字体许可](references/OFL.txt) · [冬日音效与配乐说明](references/winter/来源.md)
