"""Build standalone annual reviews with Python 3.9+."""
import argparse
import json
import re
import shutil
from pathlib import Path

REF = Path(__file__).resolve().parents[1] / "references"


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def text(v, size, key, empty=False):
    check(isinstance(v, str) and (empty or v.strip()) and len(v) <= size
          and not re.search(r'[<>&\x00-\x1f]', v),
          f"{key} 应为不超过 {size} 字的单行纯文本，避免 < > &")
    return v.strip()


def number(v, key, hi=99999):
    check(type(v) is int and 0 <= v <= hi, f"{key} 应为 0 至 {hi} 的整数")
    return v


def rows(d, key, fallback, lo, hi, a, b):
    values = d.get(key, fallback)
    check(isinstance(values, list) and lo <= len(values) <= hi, f"{key} 需要 {lo} 至 {hi} 组")
    result = []
    for i, row in enumerate(values, 1):
        k = f"{key} 第 {i} 组"
        check(isinstance(row, list) and len(row) == 2, k + " 需要两个字符串")
        result.append([text(row[0], a, k, key == "months"), text(row[1], b, k, True)])
    return result


def compile_story(d):
    check(isinstance(d, dict), "输入应为 JSON 对象")
    keys = "name year word opening moments metric hours months lines secret goal question answer motto gifts ending"
    check(not set(d).difference(keys.split()), "未知字段 " + str(set(d).difference(keys.split())))
    name = text(d.get("name"), 10, "name")
    year = number(d.get("year"), "year", 9997)
    check(year >= 1000, "year 需要四位数")
    y = str(year)
    word = text(d.get("word"), 2, "word")
    motto = text(d.get("motto", "向前走"), 3, "motto")
    check(len(motto) == 3, "motto 需要三个字")
    opening = text(d.get("opening", f"{name} 的这一年"), 16, "opening")
    main = rows(d, "moments", [], 1, 7, 7, 10)
    works = main + [["", ""] for _ in range(7-len(main))]
    months = rows(d, "months", [["", ""]]*12, 12, 12, 6, 6)
    quotes = rows(d, "lines", [[b or a, a if b else ""] for a,b in main], 1, 24, 22, 12)
    river = (quotes + [["",""]]*4)[:4]
    secret = rows(d, "secret", main[:3], 1, 3, 10, 10)
    secret += [["",""]]*(3-len(secret))
    end = d.get("ending", ["写给看到这里的你", "新年快乐", "谢谢你陪我走过这一年", "明年见"])
    check(isinstance(end,list) and len(end)==4, "ending 需要四行")
    end = [text(line, 18, "ending", True) for line in end]
    metric = d.get("metric", ["我想记住的瞬间",len(main),"个"])
    check(isinstance(metric,list) and len(metric)==3, "metric 需要标题、数量、单位")
    title, count, unit = text(metric[0],16,"metric"),number(metric[1],"metric"),text(metric[2],4,"metric")
    timed = "hours" in d
    hours = d.get("hours",[1]*24)
    check(isinstance(hours,list) and len(hours)==24, "hours 需要 24 个整数")
    total = sum(number(v,"hours") for v in hours)
    check(not timed or ("metric" in d and total == count and total > 0), "hours 总和必须等于正数 metric 数量")
    # 按累计占比取整，始终恰好分完所有珠子。
    cuts = [round(sum(hours[:i])*9060/total) for i in range(25)]
    petals = [r-l for l,r in zip(cuts,cuts[1:])]
    night = f"{sum(hours[:6])/total:.1%}".replace(".0%","%")
    goal = d.get("goal", ["一年里的月份",12,12])
    check(isinstance(goal,list) and len(goal)==3, "goal 需要名称、目标、实际")
    label = text(goal[0],10,"goal")
    plan, done = (str(number(v,"goal",9999)) for v in goal[1:])
    check(plan!="0", "目标应大于零")
    cards = rows(d, "gifts", list(map(list,zip(["灯","星星","怀表","信","袜子","护手霜","元宝"],
        ["愿你回家时有灯亮着。","抬头看看今晚的星星。","留一小时给自己。","给老朋友写一封信吧。","愿你整个冬天都暖和。","辛苦了一年的双手，也该休息了。","祝你新年有余。"]))),7,7,6,48)
    question = text(d.get("question","这一年，什么最值得记住？"),20,"question")
    answer = text(d.get("answer","，".join(filter(None,main[0]))),24,"answer")
    sign = f"{name} · {y} 冬"
    common = dict(year=y,word=word,works=works,months=months,river=river,sign=sign,last=motto)
    clock = "凌晨 0 至 5 点占 " + night if timed else "把一天织成二十四盏灯"
    month_title = "十二个月" if "months" in d else "十二个月，留点空白给自己"
    beads = dict(common, first=[opening,"向下滑动"], quotes={"all":quotes},secret=secret,
                 petals=petals,score=f"{done} / {plan}",goal=label,wish=end,scenes=[
        {},dict(big=f"{count:,}",bs=title,t=title,q="轻轻拨动珠子，看看那些瞬间"),
        dict(big=word,bs="我的年度词",t="年度词",q=opening),
        dict(t=main[-1][0],q=main[-1][1]),dict(t=main[0][0],q=main[0][1]),
        dict(t="这一年，想记住的事"),dict(big=y,bs="这一年的十二个月",t=month_title),{},
        dict(t="夜色里的一串蓝珠"),
        dict(big=night if timed else "24",bs="凌晨 0 至 5 点的占比" if timed else "一天的小时数",
             t=clock if timed else "一天里的光"),
        dict(t="二十四小时",q="每瓣大小对应这个钟点的占比" if timed else "每一瓣，都是一小时"),
        dict(t=question,q=answer),dict(big="私藏",bs="想留给自己",t="想留给自己"),
        dict(big=plan,bs=label,t="年初的目标" if "goal" in d else label),
        dict(t=label+" · 实际完成 "+done if "goal" in d else "走过四季"),
        dict(t="写给明年的自己"),dict(t="一只猫，陪你过冬"),dict(big=y,bs=name+" 的一年",t=name+" 的一年",q=end[1]),
        dict(t="最后，还有一份冬日礼盒"),dict(t="拆开"),dict(t="写给看到这里的你")])
    winter = dict(common, count=f"{count:,}",unit=unit,hours=hours,timed=timed,gym=[done,plan],
        quotes=quotes,night=quotes,cards=cards,gift=[row[0] for row in cards],wish="新年快乐",
        caps=[[opening,"向下滑动"],[f"点一朵蘑菇，夸夸 {y} 年的自己",""],[title,"点一下，翻看回忆"],
              [clock,"点灯查看每个钟点" if timed else "点一下，翻看回忆"],["年度词",word],
              ["想记住的瞬间",""],[month_title,""],["",""],[label,"实际完成 / 年初目标" if "goal" in d else "四季走了一圈"],
              ["写给明年的自己",""],["冬日礼盒","点一下拆开"],["七份礼物","点一下读卡片"],["写给明年的自己",""],["给宇宙传讯","点雪地，种一朵蘑菇"]],
        opened=["一共七格","再往下滑，看看礼物"],end=end,letter=["给一年后的自己写一封信",f"{year+1} 年的最后一天，再回来打开"],socials=[])
    return name,year,beads,winter


def build(d, out, theme="both", track=1, box=False):
    name,year,beads,winter = compile_story(d)
    check(not out.exists() or (out.is_dir() and not any(out.iterdir())), "输出目录非空，请换一个新目录")
    check(1 <= track <= (4 if theme=="beads" else 2), "珠子可选 1–4，冬日或双版可选 1–2")
    check(not box or (theme!="beads" and "gifts" not in d), "智谱原盒仅适用于冬日，请省略 gifts")
    if box:
        winter.pop("cards")
        winter.update(gift=["GLM 暖光台灯","智仔","人头马 XO","一封信","圣诞袜","护手霜","金元宝"],opened=["一共七格","再点一下，看实物"])
        winter["caps"][10:12]=[["智谱冬日礼盒","点一下拆开"],["七份礼物","点一样，看实物"]]
    for key,data in [("beads",beads),("winter",winter)]:
        if theme not in (key,"both"):
            continue
        dest = out/key if theme=="both" else out
        dest.mkdir(parents=True,exist_ok=True)
        template = "winter-box" if box and key=="winter" else key
        html = (REF/(template+".html")).read_text(encoding="utf-8")
        values = dict(DATA=json.dumps(data,ensure_ascii=False),MARK=f"{name} {year}",
                      YEAR=str(year),NEXT=str(year+1),AFTER=str(year+2))
        html = re.sub(r"@@([A-Z]+)@@",lambda m:values[m[1]],html)
        credit = (REF/"author.html").read_text(encoding="utf-8")
        html = html.replace("</body>",credit+"</body>")
        shutil.copyfile(REF/"OFL.txt",dest/"OFL.txt")
        shutil.copyfile(REF/"font.woff2",dest/"font.woff2")
        shutil.copyfile(REF/key/f"bgm{track}.mp3",dest/"bgm.mp3")
        if key=="winter":
            shutil.copyfile(REF/key/"雪.js",dest/"snow.js")
            if box:
                shutil.copytree(REF/key/"实物",dest/"实物")
        (dest/"index.html").write_text(html,encoding="utf-8")
        print(dest.resolve()/"index.html")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input",type=Path)
    parser.add_argument("output",type=Path)
    parser.add_argument("--theme",choices=["beads","winter","both"],default="both")
    parser.add_argument("--track",type=int,default=1)
    parser.add_argument("--zhipu",action="store_true")
    args=parser.parse_args()
    try:
        build(json.loads(args.input.read_text(encoding="utf-8-sig")),args.output,args.theme,args.track,args.zhipu)
    except (ValueError,OSError) as e:
        parser.error(str(e))
