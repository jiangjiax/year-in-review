# 把这一年，做成一个可以慢慢翻的网站

**[下载完整 Skill](https://github.com/jiangjiax/year-in-review/archive/refs/heads/main.zip)**　·　[鲤哥 builder 的小红书](https://www.xiaohongshu.com/user/profile/621120b200000000100083d8)　·　[B 站](https://space.bilibili.com/9075630)

**源码公开，个人自用免费，禁止商用。** 可以修改模板，做自己的年度网站并免费分享成品。请保留模板署名。详见[个人非商业使用许可](LICENSE)和[素材授权说明](ASSETS.md)。

同一份回忆，做成两种模样。两套模板都带动画、配乐和音效。

- **一堆珠子**　滚动页面，看 9,060 颗珠子聚成不同的图案。
- **冬日来信**　一针一针织出年度关键词，拆开礼盒，给明年留一封信。

## 一份回忆，两种模样

以下是用[虚构示例](references/example.json)生成的网页实拍。点击图片可查看大图。

| 一堆珠子 | 冬日来信 |
| :---: | :---: |
| [![粉钻与年度开场白](docs/previews/diamond.jpg)](docs/previews/diamond.jpg) | [![针织的 2026 与小黑猫](docs/previews/sweater.jpg)](docs/previews/sweater.jpg) |
| [![彩珠聚成楼阁与飞鸟](docs/previews/tower.jpg)](docs/previews/tower.jpg) | [![戴眼镜的小黑猫走进蘑菇林](docs/previews/kitten.jpg)](docs/previews/kitten.jpg) |
| [![珍珠月亮与彩色珠河](docs/previews/moon.jpg)](docs/previews/moon.jpg) | [![小黑猫在雪地里看星星](docs/previews/night.jpg)](docs/previews/night.jpg) |
| [![珠子猫与这一年的回忆](docs/previews/cat.jpg)](docs/previews/cat.jpg) | [![可以点开拆封的冬日礼盒](docs/previews/gift.jpg)](docs/previews/gift.jpg) |

## 做一份自己的年度总结

1. 下载并解压，用 AI 编程工具打开能看见 `SKILL.md` 的文件夹。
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

## 使用与分享

- **个人自用**　可以学习、修改和制作个人年度回顾，免费分享自己的非商业成品。你的文字、数据和照片仍归原权利人。
- **禁止商用**　未经另行书面授权，不可接单代做、销售模板、做付费课程、用于品牌推广或商业建站服务。
- **素材另计**　字体、音乐、音效、图片和品牌素材有各自的授权范围。公开发布前，请确认配乐使用权，无法确认时用有权公开使用的音乐替换成品中的 `bgm.mp3`。默认礼盒是祝福卡，视频中的智谱实物礼盒可按 [Skill 说明](SKILL.md)选用。

[项目许可](LICENSE) · [素材授权说明](ASSETS.md) · [字体许可](references/OFL.txt) · [冬日音效与配乐来源](references/winter/来源.md)
