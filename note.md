# 2026/11/4

### 做了什么
name.py：把 "  li   ming  " 去掉两端空格、切成两段，取首字母大写加 "."，输出 L.M.，再查看名字和分段长度。
lab_types.py：七条动手检测——type()、/ 与 // 与 %、** 幂、round()、len()/upper()/split()、字符串 * 和 +、整数加浮点。
bmi.py：输入身高体重算 BMI，用 if/elif 分偏瘦/正常/偏胖/肥胖。
grade.py：输入成绩，先挡 0–100 之外，再按 90/80/70/60 分 A–F。

### 学到了什么
input() 拿到的永远是 str，要算数必须先 float() 或 int() 转换——这是今天最大的收获。
f-string 里 {bmi:.2f} 是两位小数，格式说明必须写在花括号里面。
/ 得到浮点，// 是整除，% 是取余；type() 看类型，round(x, 2) 保留两位。
.strip() 去两端空白，.split() 按空白切成列表，可以接着取 p[0](#references "citation")。
if/elif/else 从上往下判断，第一个成立就停，后面的不再看。

### 卡在哪
一开始直接拿 input() 的结果去做除法，str 不能参与算术，必须先转换。
逗号版 print(bmi, label) 里写 .2f 完全无效，点号两位小数只认 f-string 的花括号。

### 明天从哪继续
11/5：循环。用 while 和 for 写猜数字游戏，练计数器和提前跳出。

# 2026/11/5

### 做了什么
guess.py：电脑在 1–100 里随机取一个数，最多猜 6 次，每次告诉"太大了/太小了"，猜对报出用了第几次，6 次用完打印答案。
lab_loop.py：range() 三种写法、for 累加求和、while 计数器。

### 学到了什么
while 循环的计数器要自己维护，Python 没有 i++，只能写 i += 1。
range(1, 6) 右端不含，只到 5；而 random.randint(1, 100) 两端都包含。差一个的坑这两种写法正好相反，要分开记。
break 提前跳出整个循环，"猜对了"之后不再继续问。

### 卡在哪
写 i++ 直接报错——Python 没有自增运算符，这个习惯得从别的语言里改掉。
range 的右端不含容易算错一次，写完要盯着数字念一遍。

### 明天从哪继续
11/6：用循环打印九九乘法表，练 end="" 不换行和定宽对齐。

# 2026/11/6

### 做了什么
table.py：用两层 for 打印九九乘法表，第 i 行只打到 i*j，每格定宽 8 个字符，行末换行。

### 学到了什么
print(..., end="") 让这一行不换行，一整行打完后用空的 print() 补一个换行。
定宽用 f"{cell:<8}"：< 左对齐，8 是总宽度，补空格到 8 位，表格才对得齐。
内层 range(1, i+1) 让第 i 行正好打 i 格，自然形成三角。

### 卡在哪
宽度只能作用于整个值，不能只给后面某一小段定宽；必须先把一格拼成完整字符串 cell，再对 cell 定宽，否则列还是会歪。

### 明天从哪继续
11/7：不看书，把前四天的程序盲写一遍，检验哪些是真会、哪些只是看着眼熟。

# 2026/11/7

### 做了什么
day7/ 目录里盲写重写五个程序：r_bmi.py、r_grade.py、r_guess.py、r_hello.py、r_table.py，全程不翻之前的代码。

### 学到了什么
盲写和看着写是两件事——能默写出来才算会。
重写 r_bmi.py 时把输出改成 {result:.2f}，"你的BMI：22.86"比第一次干净多了。

### 卡在哪
整体还算顺利，没卡住。但变量名拼写不稳：hight 应该是 height，hight_m 也一样，跑得通但读起来别扭，以后拼错的变量名最容易在回头改代码时找不到。

### 明天从哪继续
11/8：复盘 + 虚拟环境，搞清楚 .venv 到底隔离了什么。

# 2026/11/8 复盘

### 做了什么
确认 .venv 隔离有效：删掉能重建 = 只依赖 requirements.txt。

### 学到了什么
不建 venv 的话，pip install 全局只有一份 site-packages，多项目会版本冲突，
且装坏系统 Python 时没有"删掉重建"这个退路。venv 的成本是 1 分钟，不建的成本是几小时。

### 卡在哪
暂时没有——但还没试过"删掉 .venv 再重建"这条命令，只是推理。

### 明天从哪继续
11/9：函数。把 BMI、成绩分档这些重复逻辑收进 def 里，用 return 交结果。

# 2026/11/9

### 做了什么
func.py：c_to_f 摄氏转华氏、grade 分数分档（带 0–100 边界保护）、row 打印乘法表某一行、main() 串起来依次调用。

### 学到了什么
def 定义函数，参数写在括号里，return 把结果交回调用处。
没有 return 的函数返回 None，拿它去格式化就会出事。
默认参数 end=9：不传就用 9，传了就按传的来。
参数顺序有硬规则：有默认值的必须排在没默认值的后面。

### 卡在哪
def f(a=1, b): 报 SyntaxError: parameter without a default follows parameter with a default——默认参数不能排在无默认参数前面。
函数体忘了缩进报 IndentationError。
函数忘了写 return，再拿回来做 :.2f 格式化，报 TypeError: unsupported format string passed to NoneType.__format__——没想到是"没返回值"引起的。
return 后面的代码静默不执行，不报错也不提示，最容易看漏。

### 明天从哪继续
11/10：模块。把这些函数挪进 tools.py，用 import 在别的文件里调用。

# 2026/11/10

### 做了什么
tools.py：把 c_to_f、grade、row 三个函数放进去。
day10.py：先 import tools 用 tools.c_to_f(0) 调用，再 from tools import c_to_f, grade 直接调用，最后打印 tools.__name__ 观察模块名。

### 学到了什么
import 会把被导入的文件整个执行一遍——所以 tools.py 里的 print 会跟着跑。
if __name__ == "__main__": 只有本文件直接运行时才执行块内代码，被 import 时不执行。这是防止"一 import 就打印一堆"的标准写法。
from m import f 只拿指定的名字，调用时不用写前缀。
同一进程里第二次 import 不会重新读文件，模块已经缓存了。

### 卡在哪
自己写了个 random.py 做实验，结果 import random 拿到的是自己写的 randint，真打出 42——文件名和标准库同名，会把自己的文件顶上去。禁区：random.py / math.py / time.py / json.py / os.py / sys.py / string.py / email.py / types.py。
import toolz 报 ModuleNotFoundError（模块不存在），from tools import c2f 报 ImportError（模块在、名字不在），两种错要分得清。

### 明天从哪继续
11/11：文件读写。把分数存进 scores.txt，用 with open + enumerate 逐行读出来统计。

# 2026/11/11

### 做了什么
写了 scores.txt 四行数据（张三,88 李四,95 王五,72 赵六,60），report.py 用 with open + enumerate(f,1) 逐行读，算出人数、总分、平均分、最高分，写进 report.txt。

### 学到了什么
enumerate(f, 1) 一次同时给行号和内容，空行也照样占行号。
strip() 必须最先做，每行结尾带 \n，不 strip 的话名字里会留着换行。
坏行只报 ValueError 分不出原因，必须打印 repr(line) 才看得见是全角逗号、空格还是 Tab。

### 卡在哪
把报表写进了数据文件：DST 写成 scores.txt，用 "w" 一打开就把四行原始数据清空了。
之后重跑只报 ZeroDivisionError: division by zero——不是逻辑写错，是数据先没了。
"w" 是清空再写，不是追加，这个必须先想清楚再落笔。

### 明天从哪继续
文件读写基本走通。明天学 try/except：读到"分数不是整数"这种坏行时，不中断、报出行号、跳过继续读下一行。

# 2026/11/12

### 做了什么
写 safe_load.py：读分数文件，坏行跳过并报行号，好行照常返回。
加练 practice.py：用 try/except 包住 int() 的转换，让四个值全部跑完。

### 学到了什么
int() 只认整数字面量。' 88 ' 和 '88\n' 能过（两端空白自动吸掉），但 '88.0' 和 '88分' 都报 ValueError。
要小数得用 float()；可 int(float('88.9')) 会悄悄变成 88，所以坏行应该报出来让人看，不该替它猜。
try 只包 int(raw) 这一句，报错才知道是哪一步出的问题。
except ValueError as e 能拿到原始错误信息，比只写一句"转换失败"有用得多。

### 卡在哪
我原以为 '88分' 和 ' 88 ' 会崩、'88.0' 能过，实际正好反了。
更关键的是：未捕获的 ValueError 会在第二行就终止整个程序，后面几行根本没执行，
所以我之前从输出里"推断"出 ' 88 ' 也会崩，其实那一行从来没跑过。

### 明天从哪继续
11/13：JSON / csv 模块。今天 safe_load.py 手写的 split + 判断，用 csv 模块几行就能替掉。

# 2026/11/13

### 做了什么
safe_load_v2.py 用 csv 模块重写；json_io.py 完成 txt→json→读回

### 学到了什么
今天至少有三条：strip 要用 = 接住、手写 split 遇引号会错位、json 带类型

### 卡在哪
盲敲漏了 strip()，靠对照才发现。原因：不知道它为什么存在

### 明天从哪继续
11/14：`pathlib` 路径操作 + 搞清「当前工作目录」。今天写的 `SRC = Path("scores.txt")` 是相对路径，只在 `D:\Project\py8w` 里跑得通，换个目录运行就找不到文件。
遗留：`accumulator.py` 三处 `tires` 拼写错（应为 `tries`）；`bmi.py` / `grade.py` / `r_bmi.py` 的 `hight` 未改。

# 2026/11/14

### 做了什么
paths.py 摸清三个「在哪」；safe_load_v2.py 改用 __file__

### 学到了什么
相对路径的起点是 cwd 不是脚本、__file__ 是稳定锚点、Path.cwd() 会变、Path().parent取父目录

### 卡在哪
row取值时，下标从1开始了，看之前记录才发觉。

### 明天从哪继续
11/15：周日复盘，不学新内容。先把两次没落盘的东西补上——`.gitignore` 删掉 `tricky.csv` 那行后 `git add tricky.csv`；`safe_load_v2.py` 删首行空行、`import csv` 挪到 `from pathlib` 之后、`SRC` 改成 `Path(__file__).parent / "scores.txt"`、`print(f"  {name}: {score}")` 补回两个空格；然后在 `tmp_test/` 里跑 `python ..\safe_load_v2.py`，必须仍读到 4 条。
复盘重点：这周撞了五次「不报错的错」——`strip()` 没用 `=` 接住、手写 `split` 遇引号错位、`json` 的 `"1"` 是 `str`、`.gitignore` 静默拦掉手写数据、`p.suffix` 是 `".txt"` 不是 `"txt"`。
遗留：`accumulator.py` 三处 `tires`→`tries`；`bmi.py` / `r_bmi.py` 的 `hight`→`height`。

# 2026/11/15 
## 复盘（11/9–11/14）
### 这周做了什么
- 11/9  函数：def / return / 默认参数
- 11/10 模块：import / `__name__` / from import
- 11/11 文件读写：with / enumerate / writelines
- 11/12 异常：try/except 只包 int(raw)
- 11/13 csv/JSON：标准库替掉手写 split
- 11/14 pathlib：cwd 与脚本目录的区别
- 11/15 删除accumulator无关变量并修改变量名，增加grade的异常判断，修改bmi的变量名
- accumulator.py：sum→total（4处，原遮蔽内置 sum）、tires=0 三行删除（死代码，改名无效）
- bmi.py：hight_m→height（2处）、weight_h→weight（2处，注意不是 height）
- r_bmi.py：hight→height（2处），weight 本来就对
- grade.py：补 try/except ValueError + math.isnan，26 组输入全过

### 这周的六个「不报错的错」
1. `strip()` 不用 `=` 接住，`if l.strip()` 只判断不改 l
2. 手写 `split` 遇引号内逗号，列会错位但照样返回
3. `json` 的 `"1"` 是 str，`+ 1` 才报错
4. `.gitignore` 拦了手写测试数据，`git add` 静默跳过
5. `p.suffix` 是 `".txt"` 不是 `"txt"`
6. 两个 pip 不是冲突
where.exe pip 列出 2 条 = 按 PATH 顺序列出全部同名命令，不是报错。
venv 的 Activate.ps1 第 246-247 行：先用 _OLD_VIRTUAL_PATH 存原 PATH，
再把 .venv\Scripts 插到最前。deactivate 再还原。
裸写 pip 只执行第一条 → 顺序决定装到哪里。
venv 里其实有 3 个壳子：pip.exe / pip3.exe / pip3.11.exe。
真正的 pip 是 Lib\site-packages\pip\ 目录，壳子删了 python -m pip 照样用，
但 ensurepip 不会把它装回来（实测删 pip.exe 后 ensurepip --upgrade 无效果）。
结论：一个都别删，命令一律写 python -m pip。
（六条是同一个模式：跑得通，但结果错）

### 卡在哪
print 缩进补错成 `name:` 格式，在写循环读取时还是有点不太明白不知道该怎么写，想了一下是根据数据格式进行判断
try/except ValueError 只拦「字符串不能转数字」，拦不住 nan。
float('nan') 是成功转换，不抛异常；而 nan 的所有比较都返回 False，
于是绕过「无效输入」门一路滑进 else，输出「F，不及格」还不报错。
识别：math.isnan(x) 或 x != x。

## 加学
### 做了什么
- python -m pip 自证归属（sys.prefix 含 .venv、pip --version 路径含 .venv）
- install requests：1 个库带进 4 个依赖，freeze 0 行 → 5 行
- requirements.txt 入库（git check-ignore 确认未被忽略）
- day16.py：requests.get(timeout=5) → raise_for_status → json() → 落盘 ensure_ascii=False
- 主动删 tmp_test 重跑，验证 mkdir 在函数内

### 学到了什么
- pip 是独立程序，裸写 pip 有歧义；python -m pip 用「当前这个 python」的 pip
- 依赖：只要 requests，来 certifi / charset_normalizer / idna / urllib3
- 失败分两层：网络层（Timeout/ConnectionError，拿不到 status_code）vs HTTP 层（403/404，能拿到 status_code）
- raise_for_status() 把 HTTP 层失败变成异常；RequestException 是三者共同父类，一句兜住
- 403 ≠ 404：403 是「不给你」，404 是「没有」
- r.json() 里的数字还是 int，不用再转

### 卡在哪
执行时显示了r.json()但是有报错No such file or directory，发现是没写创建文件语句

### 验收通过 ≠ 参数生效
day16.py 落盘后看到结构正确，就以为 ensure_ascii=False 验证过了。
但 jsonplaceholder todo/1 全是英文，实测参数开与关输出逐字节相同。
ensure_ascii 只影响非 ASCII 字符的 \u 转义，数据里没有汉字，它就没有作用对象。
真正被验证的：indent=2、False→false、dict 保序。
教训：验收标准要保证「被验的东西的作用对象」真的出现在数据里。

### 明天从哪继续
- 编码坑：响应头没有 charset 时 requests 会猜编码
  （text/html 猜 ISO-8859-1，中文必乱码）；
  最阴的是 r.json() 在编码猜错时不报错，返回键名乱码的 dict，rc=0。
- 补完 Get-Content tmp_test\remote.json 的确认

### 补：ensure_ascii=False 双向验证完成
python -c ... 写入 {'备注':'中文'} 到 t.json（encoding='utf-8'）
Get-Content t.json -Encoding utf8 → {"备注": "中文"}，汉字保住。

- 参数只管非 ASCII 字符：True/省略 → \u5907\u6ce8；False → 备注。
  上次 todo/1 全英文，开关拨哪边都一样，所以什么也没验证。
  这次数据里有汉字，两个方向都看到了，才算验证完成。
- encoding='utf-8' 必须写在 open() 里。少了它 Windows 默认 cp936，
  文件变成 GBK 字节，和 UTF-8 字节完全不同：
  UTF-8: b'{"\xe5\xa4\x87\xe6\xb3\xa8": ...}'  GBK: b'{"\xb1\xb8\xd7\xa2": ...}'
- PS7 实测 Get-Content 默认就是 utf-8，-Encoding utf8 可以省；写着更稳，跨 PS5.1 用得上。
- open().write() 不写 with：实测 write 完文件还是 0 字节，靠 CPython 引用计数在
  进程退出时兜底 close。能跑，但不是正确写法。较短的替代：
  Path('t.json').write_text(json.dumps(...), encoding='utf-8')
- 带 BOM 的 UTF-8 文件 json.load 会 JSONDecodeError: Unexpected UTF-8 BOM。
  改 encoding='utf-8-sig' 就好。utf-8-sig 的 -sig 就是「处理签名(BOM)」。

# 2026/11/16
- ModuleNotFoundError 先查「是不是自己的文件挡住了」。
    脚本名和要 import 的库同名时，当前目录（sys.path[0](#references "citation")）里那个同名 .py
    会被优先导入，然后再去 import 它自己的子模块，直接失败。
    报错文案 'requests' is not a package = 单文件模块没有 __path__。
    排查顺序：print(模块.__file__) → 再 pip freeze。
    注意：python -c 在当前目录下同样中招。

22. 乱码形态反推编码层（修正版）。
    GBK字节 b'{"\xd0\xd5\xc3\xfb":"\xd5\xc5\xc8\xfd"}' 四种还原：
      encoding='gbk'         → {'姓名': '张三'}
      encoding='ISO-8859-1'  → {'ÐÕÃû': 'ÕÅÈý'}        à-ÿ 区单字节字符
      encoding='utf-8'       → {'\ufffd\ufffd\ufffd\ufffd': '\ufffd\ufffd\ufffd\ufffd'}         errors='replace' → U+FFFD
      encoding=None          → {'俷靡': '桲ʊ'}          guess_json_utf 失败 → 回落 .text → apparent_encoding
    像汉字但读不通 = 被双字节编码误解。apparent_encoding 每次猜的可能不同
    （CP949 / big5hkscs 都出现过），不能背具体字样。

23. 诊断语句的位置决定它能证明什么。
    get_encoding_from_headers(空 CaseInsensitiveDict) 必然返回 None，
    所以「headers 还没赋值就打印 encoding」是假验证。
    查输出之前先打印输入：dict(r.headers) 是不是已经填上了。
## 11/17 编码

24. 乱码还原 = 用错的那个编码压回字节，再用对的编码解。
    可逆的唯一标准：能不能原样压回原字节。
      iso-8859-1/latin-1  -> 一字节一字符，永远可逆
      gbk/big5/big5hkscs  -> 通常可逆
      errors="replace"    -> 不可逆！非法字节已被 U+FFFD 顶替，字节值丢失
    不可逆现场：'{"\ufffd\ufffd\ufffd\ufffd"}' 再 encode 成 utf-8 再 decode('gbk') = '{"锟斤拷"}'
    字节从 15 膨胀到 31，d0 d5 c3 fb 已经不在了。
    手工三步：看码位（是否都 <= 0xFF）-> 压回字节 -> 逐个试解码。

25. candidates() 是候选生成器，不是判断器。
    四组里只有两组排第一可信：application/json 组最高分是 cp949 的 '占쏙옙'（错），
    charset=gbk 组 gb18030 和 cp949 同分 1.00。
    遇 U+FFFD 就短路返回，别硬猜。

26. r.json() 和 r.text 在 encoding 已设时必然一致（json.loads(r.text)）。
    唯一差异是 encoding is None 时 json() 走 guess_json_utf 绕开 .text。
    「json() 更准」这个说法我实测 26 个 UTF-8 样本找不到反例，没有证据，别当结论抄。

## 11/18 编码续 + 综合任务

### 做了什么
- 定位 candidates() 报错真因：短路分支 5 个字段、正常分支 4 个，四组里只有一组触发
- 四组 Content-Type 全部复现一遍，确认三组正常、application/json 那组炸
- 抓真实站点看 encoding 与 meta 的关系（百度 / 新浪 / python.org / 163 / qq）
- 存盘后读回发现长度相同但 == 为 False，定位到 3 处 \r 被换成 \n

### 学到了什么

27. '����' 是 4 个 U+FFFD，不是 2 个字符。
    原名 '姓名' 只有 2 个字符，'姓名'.encode('gbk') = b'\xd0\xd5\xc3\xfb'，
    四个字节按 utf-8 读，每个字节单独失败一次，各补一个 U+FFFD。
    0xd0 / 0xd5 / 0xc3 落在 UTF-8 lead 区间（0xC2-0xF4）但缺合法续字节；
    0xfb 连 lead 都不可能是，直接失败。
    所以是长度膨胀，不是两个键粘成一个。
    连带：data['姓名'] 报 KeyError，list(data.keys()) 才是 ['\ufffd\ufffd\ufffd\ufffd']，
    KeyError 不会提示「有个长得像的坏键」。
    改对编码会改变数据形状，已经按坏键落盘的数据要再撞一次 KeyError。

28. 存盘再读回，长度一样但 == 为 False（Windows 文本模式偷换换行）。
    r.text 长度 2349，写进文件读回来长度还是 2349，== 却是 False。
    逐位对比只有 3 处不同：位置 15、1829、2347，原文 '\r'(U+000D) 变成读回的 '\n'(U+000A)。
    修法：open(..., newline="")，加完 == 变 True。
    规矩：存 HTML 这类原始文本要字节级还原，必写 newline=""；
    csv 模块必写；普通日志可以不写。

29. too many values to unpack 不告诉你多几个。
    解包器读到第 5 个元素当场抛，不需要数完，所以这句报错永远没有 got N。
    not enough 才带 got N。
    更坑的是字符串和元组报这一句一模一样：'cp949' 是 5 个字符，
    for a, b, c, d in ['cp949', ...] 也报 too many。
    所以看报错文本分不出「字段太多」还是「返回的是字符串」。
    判据只有实测：print(type(res[0](#references "citation")).__name__, len(res[0](#references "citation")))。

30. 同一函数两个分支返回的元组形状必须一致（今天真正的根因）。
    短路分支 return [(-1, 0, "-", "-", "含 U+FFFD，不可逆")] 是 5 个字段，
    正常分支 out.append((score(fixed), back, fwd, fixed)) 是 4 个字段。
    结果四组里只有 application/json 那组 text 含 U+FFFD 触发短路，
    只有这一组炸，其余三组照常跑完 —— bug 藏得很深。
    给函数加特例分支时，先把 return 的形状对齐，再改逻辑。
    顺带记住报错位置和出错位置是两处：for 那行是解包失败点（消费方），
    形状问题在函数里（生产方）。

31. candidates() 是候选生成器，不是判断器（补实证）。
    形状修好后，text/html;charset=gbk 组仍有两条 1.00 同分：
      gbk   压回、gb18030 再解  1.00  '{"姓名":"张三"}'   对
      utf-8 压回、cp949 再解    1.00  '{"冶볟릫":"졽툒"}'   错
    同分靠 sort 稳定性决定谁排前面，是运气不是判断。
    原因：'冶볟릫' 也是合法常用汉字，is_common_han 全判真，分数打满。
    结论：编码该由响应头和 meta 定，不能靠试。

32. 编码三层优先级（今天定的交付规则）。
    第一层：响应头 Content-Type 里有 charset，直接用。
    第二层：没有，看页面开头 2KB 的 meta charset。
    第三层：还没有，用 r.apparent_encoding 兜底。
    依据：requests 只在响应头写了 charset 时才给对 encoding；
    text/html 不带 charset 时一律回落 ISO-8859-1，中文必乱码。
    r.json() 同样中招：编码猜错不报错，返回键名乱码的 dict，rc 还是 0。

33. 真实站点实测（同一份字节，两种编码两种结果）。
    www.baidu.com   200, text/html（无 charset）, encoding=ISO-8859-1, meta 写 utf-8, apparent=utf-8
    www.sina.com.cn 同上
    www.python.org  200, text/html; charset=utf-8, encoding=utf-8（走第一层）
    www.163.com     403
    www.qq.com      501, Content-Type 为空, encoding=None
    百度同一位置：ISO-8859-1 读出来是乱码，utf-8 读出来是「百度一下，你就知」
    字节数 2443，ISO-8859-1 文本 2443 个字符，utf-8 文本 2349 个字符。

34. 截图里的残留代码和真实文件要分开看。
    那行 if() 如果真在文件里，整个文件根本跑不起来，先报 SyntaxError: expected ':'。
    能拿到 ValueError，说明它不在真实文件里，是粘贴残留。
    判据：Python 是整体编译再执行，语法错的文件连第一行都跑不到。

### 卡在哪
同一个 candidates() 报错，我猜了三次：先说 got 3（方向反了），
再说可能是返回字符串（这次真说中了一半，但根因不是它），
最后靠逐组打印首元素的 len 才确定是分支形状不一致。
教训：没有实测形状之前，所有猜测都只是猜测，别先改代码。

### 明天从哪继续
11/19：day18.py 端到端跑通（还没开始写）。
- 至少跑 https://www.baidu.com（走第二层）和 https://www.python.org（走第一层），两个网址走不同分支才算过
- 打印：URL / Content-Type / 有没有 charset / meta 声明 / apparent / 最终 encoding
- 故意按错误编码读一次，把乱码原样打印出来
- 正则 `<title>`(.*?)`</title>`，Flags 写 re.S | re.I
- 存 data/page.html（newline=""）和 data/info.json（ensure_ascii=False），存完读回验证
- 补交加练：一行代码证明 r.text 由 r.content 按 r.encoding 解码而来
- 遗留：11/17 加练（mojibake 怎么来的、能不能还原）未交；candidates() 的元组形状还没修

---

# 2026/11/17 – 11/23（补记于 11/23，依据对话记录，非当天落盘）

> 更正：11/17、11/18 其实已在旧文件里（`## 11/17 编码`、`## 11/18 编码续 + 综合任务`，条目 24–34 已落盘）；
> 真正没写进 note.md 的是 **11/19–11/23 这五天**。补记只写有命令输出或实测支撑的部分；没凭证的不写。

### 11/19–11/21 day18 三次降级
- 11/19 要求独立写 day18 → 未写出。11/20 改逐行填空（只留 A=`m.group(1)`、B=`resp.content`）→ 仍未写出。
- 11/21 再改为「今天不写 day18，只做无网络无正则的脊椎实验」→ 三段实验全部跑通，数据进条目 35、36、37。
- 11/22 判定：day17/day18 属**第 5 周**（网络请求）主题，不是第 3 周交付物，不挡第 3 周晋级。
  旧条目 L405「11/19：day18.py 端到端跑通」的计划作废，改挂 11/30 起。

### 11/22 复盘日：站点复测，推翻两条旧结论
- 复测三个站点，**新浪旧结论正式作废**（见条目 38、39）。
- 新事实：真实站点字节数逐日变，不能当回归基线（见条目 40）。

### 11/23 第 3 周交付物：venv 真重建闭环（首次由命令认定，不是由我觉得「差不多」认定）
- 用户机器实测链：`Remove-Item -Recurse -Force .\.venv` → `Test-Path` = **False
` → `python -m venv .venv` →
  `sys.prefix` = `D:\Project\py8w\.venv` → `pip --version` 路径含 `.venv` →
  `python -m pip freeze` **连打两次均空** → `pip install -r requirements.txt` 装出 5 包
  （certifi 2026.10.23 / charset-normalizer 3.5.2 / idna 3.20 / requests 2.34.2 / urllib3 2.8.0）→
  `Compare-Object requirements.txt _rebuild_check.txt` **无输出** → `python .\day16.py` 跑通。
- Git：`M .gitignore` 与 `A tmp_day18/page.html` 同时出现 → 撞见条目 45 的规则现场。

---

# 2026/11/23 知识条目（接旧编号 34，从 35 起，旧编号一个不动）

## 一、脊椎图（本周期唯一主图）

```
        人看的                                          机器跑的
   +----------+  encode(表名)  +----------+  decode(表名)  +----------+
   |  字符串   | -------------->|   字节    | -------------->|  字符串   |
   +----------+                +----------+                +----------+
                                   ^
                                   |
                     encoding 就是这张表的名字
                     (utf-8 / gbk / ISO-8859-1 / ...)
```

一根脊椎，两节骨头：**字符串 <-> 字节**。门叫 `encode` / `decode`，钥匙只有一个参数：**表名**。

35. **网络上只跑字节。** `r.content` 是一坨还没查表的字节，它自己不知道自己是什么字。
    所以「抓到了」不等于「读到了」，中间必须过一次表。

36. **`encoding` 就是那张表的名字。** 字符串 -> 字节是 `encode`，字节 -> 字符串是 `decode`，
    两步都只认这一个参数。表名不同，同一串汉字的字节长度就不同：
    11/21 实测 `'姓名'` len=2 → `.encode('gbk')` 4 字节 → `.encode('utf-8')` 6 字节。

37. **来回必须同一张表；错两次里有的一次能救、一次救不回。**
    11/21 实测：gbk 字节用 latin1 读得 `ÐÕÃû`，而 `'ÐÕÃû'.encode('latin1').decode('gbk') == '姓名'` 为 **True**（**可逆，能救**）。
    但 gbk 字节用 utf-8 读报 `invalid continuation byte`；一旦加 `errors="replace"` 得到 4 个 `U+FFFD`，
    再 `.encode('utf-8').decode('gbk')` 得 `'锟斤拷锟斤拷'`（**不可逆，救不回**）。
    连旧条目 27：`U+FFFD` 是长度膨胀，不是粘成一个字符。
    判据：**能救的是「换错表」，不能救的是「换错表 + 补了替换字符」**。

38. **表名三层依据，权威性递减。** ① 响应头 `charset=`（服务器亲口说）
    ② 前 2–4 KB 的 `<meta charset>`（页面自己标） ③ `apparent_encoding`（猜）。
    旧条目 32 已定此规则；11/22 复测把它落到具体位置：
    python.org 头有 charset **且** meta 也有（pos=327）→ 判第 1 层，requests 自算 `utf-8`；
    baidu（meta pos=94）、sina（meta pos=140）头无 charset、meta 有 → 判第 2 层，
    而 requests 自算是 **`ISO-8859-1`**。

39. **旧条目 33 部分作废（2026-11-22 复测推翻）。**
    原文「www.sina.com.cn 同上（无 charset → encoding=ISO-8859-1）」**已错**：
    11/22 复测 sina 的 meta 里有 `charset`，pos=140，**第 2 层命中，正确 encoding 是 `utf-8`**。
    另：原文「www.163.com 403 / www.qq.com 501」是当时的站点状态，不作为今日结论。
    保留仍然成立的部分：`text/html` 不带 charset 时 requests 回落 `ISO-8859-1`。

40. **真实站点字节数逐日变，不能当回归基线。**
    baidu 2381 → 17143（约 7 倍），python.org 52028 → 52252，sina 403116 → 399903。
    **能当基线的只有三样：层判据 + encoding + title 读出来通不通顺。**

41. **`r.text` 不是第二种数据，它就是 `r.content.decode(r.encoding)`。**
    表名由 requests 替你选：无 charset 且属文本类型 → `ISO-8859-1`。
    所以标题乱码时**先怀疑表名，别怀疑抓取**。自己查表（`content` + 自己判层 + `decode`）才算学会。

42. **存盘 `newline=""` 是为了别把 `\n` 换成 `\r\n`；验证只有一条正路 `read_bytes().decode(表名)`。**
    11/21 最小复现：`t='a\r\nb\nc\r'`（len=7，`\r` 2 个、`\n` 2 个）
    → 漏 `newline` 盘上变 `b'a\r\r\nb\r\nc\r'` **9 字节**；写对 `newline=""` 盘上 7 字节。
    **两种情况文本模式读回都是 False，只有字节模式读回 True。**
    这条比旧条目 28 更硬：28 只说「长度一样但 == False」，这里给出字节数和唯一正路。

## 二、venv / pip（第 3 周交付物）

43. **真重建的按钮是 `Remove-Item`，不是 `python -m venv .venv`。**
    对**已存在**的目录再跑 `python -m venv .venv`：`rc=0`、零警告、**旧包一个没掉**（实测 1 行 → 1 行）。
    这是「不报错的错」里最危险的一种：它会让 README 的复现测试变成**自证的假凭证**——
    你测了、通过了，别人照样跑不起来。
    `--clear` 是否清干净：**未在干净环境验证，不写结论**。

44. **全新 venv `pip freeze` = 0 行，这是照妖镜。**
    旧条目 L237「freeze 0 行 → 5 行」是这条的第一次记录；11/23 是第一次**全流程闭环**（见上节实测链）。
    规矩：`Remove-Item` 之后必须跟 `Test-Path` 和 `pip freeze`，两个验证步专门堵 43 的假动作。

45. **`.gitignore` 只对未跟踪文件生效。**（与旧条目 L214 是同一规则的两面，不矛盾）
    L214 说的是**未跟踪**文件被规则拦掉 → `git add` 静默跳过；
    本条说的是**已跟踪 / 已进索引**的文件，规则拦不住 → `git add` 照样加、`git commit` 照样提交。
    11/23 现场：`M .gitignore` 与 `A tmp_day18/info.json`、`A tmp_day18/page.html` 同时存在。
    解法：`git rm --cached -r tmp_day18`（**必须带 `--cached`**，不带就删磁盘文件）。
    自查：`git check-ignore -v <路径>` —— 有输出 = 规则命中并显示第几行；**无输出 = 那条规则根本没管住它**。

46. **「清空未提交记录」有三种，后果完全不同。**
    ① 退回不丢内容：`git restore --staged .`（`A`→`??`、`M`→` M`，**status 不会变空**）
    ② 合法消失：`git commit`（唯一让 status 变空的正路）
    ③ 真丢弃：`git restore .` + `git clean -fd` ★不可撤销
    判据全在 `git status -sb` 的**第一列**：出现在第一列 = 已进索引。

47. **`git add .\day17.py .\note.md` 在两者无改动时是空操作。**
    提示符直接跳回下一行，什么也不说。判据：`git status -sb` 里有没有出现 `A`/`M`。
    同族旧例：L188「row 取值下标从 1 开始」也是「执行了但意图没达成」。

48. **「已提交 / 已推送」只认命令输出，不认任何一方自述。**
    凭证两条：`git log -1 --format="%h %ci %s"` + `git status -sb` 首行 `## main...origin/main` 且下面不列东西。

49. **`pip freeze` 默认不列 `pip` 自己（`--all` 才显），所以配方不会被 pip 升级弄脏。**
    实测：`pip freeze` = `['idna==3.20']`，`pip freeze --all` = `['idna==3.20','pip==25.0.1']`。
    这解释了 11/23 一件反直觉的事：pip 从 24.0 升到 26.3，`Compare-Object` 仍然无输出。
    **不是「什么都没改」，是这条隐藏规则在起作用。** 同族：L216「两个 pip 不是冲突」。

50. **`requirements.txt` 的编码会静默改变结果。**
    GBK + 中文注释 → `UnicodeDecodeError: 'utf-8' codec can't decode byte 0xd6`，**rc=2**；
    UTF-8 / UTF-8+BOM / UTF-16LE+BOM 三种都能解析；
    **空文件 rc=0，静默成功、什么都不装**。
    同一 BOM 命运随工具不同（连 L280）：`json.load` 当场崩（须 `utf-8-sig`），`pip` 吃掉照样读。
    提炼句：**报错的程序比安静的程序善良**——pip 用 `strict`，`r.text` 用 `errors="replace"`。

## 三、跨机器 / 跨版本

51. **PowerShell 重定向的默认编码随大版本变，结论不许跨版本搬。**
    PS **5.1.26100**：`pip --version > r1.txt` 落盘头 12 字节 `FF FE 70 00 69 00 70 00 20 00 32 00` = **UTF-16LE+BOM**；
    `Set-Content -Value 'requests'` = 无 BOM。
    用户机器 PS **7.6.9**：需自验 `Get-Content -AsByteStream -TotalCount 4`（PS7）/ `-Encoding Byte`（PS5.1）。
    **此项用户侧未回报，仍是待验，不算结论。**

## 四、伏笔（11/29 复盘处理）

52. **README 复现目前依赖 jsonplaceholder 在线。** 断网时 `day16.py` 必挂。
    需加离线冒烟，或在 README 注明联网前提。
    连带待查：`data/` 是否被误写进 `.gitignore`——它是 `day16.py` 的输出目录，
    11/23 首张图有 `?? data/`、次张图消失，两种情况含义相反。

## 五、教练侧规矩（元条目，与 Python 无关但影响验收）

53. **验收标准只能长在双方都见过的实物上。**
    「脊椎图五句话」被催了 3 天，而那张图此前从未正式交付——**欠账在教练侧，不在学习者侧**。
    规则：任何口头交付要求，先落成图 / 代码 / 文件交到手上，**计时从实物到手那刻起算**。
    风险词三个：讲过、说过、你应该知道。

---

### 编号体系说明（结掉挂了 6 天的 A/B/C）
- 1–6：11/15 复盘小节内部序号（L211–L216）。
- **7–21 从未存在过**，不是被删。
- 22 起：全文知识条目编号，旧文件最大 **34**。
- 11/23 起：接 **35**，旧编号一个不动（**C 方案**，A 方案全文重编会让 L211–L216 的引用全部错位）。

### 明天从哪继续
- 0–25′：合上本文件口述脊椎图。过关线放低：**画得出三框两箭头 + 前三句顺 + 第四句敢认「这条我不知道怎么说」= 算过**。
- 第 4 周选题三候选：真实自用 / 能自动重复 / 能导出结果，每个附「我上周做它花了几分钟」。不许是爬虫、不许是记账本。
- 11/30 起：day18 端到端（第 5 周正式内容），`candidates()` 元组形状随之带走。
