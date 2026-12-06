# 泐睢字藏 · Polar-shui 水书字库

[English](README.en.md) · [水书的历史与流传](BACKGROUND.md) · [字样预览](specimen.html) · [编码表](encoding.tsv) · [致谢](ACKNOWLEDGMENTS.md) · [许可说明](LICENSE.md)

泐睢字藏（Polar-shui）整理水族传统文字水书，为贵州少数民族文字研究、教学和排版提供字体与编码表。“泐睢”是水书的水语名称，两个汉字的普通话读音分别是**泐（lè）**、**睢（suī）**。“字藏”取汇集、保存字形之意。

Polar-shui 3.0 收录 **1,835 个独立编码的水书字形**，提供原体、行草和楷书。三款字体共用 Polar 编码，也都能显示 WSF 1.000 的 471 个旧码。同一段水书可以直接换字体。

| 书体 | 字体菜单中的名称 | 桌面版                           | 网页版                               |
| ---- | ---------------- | -------------------------------- | ------------------------------------ |
| 原体 | Polar-shui       | [TTF](fonts/Polar-shui.ttf)      | [WOFF2](fonts/Polar-shui.woff2)      |
| 行草 | polar-shui-chao  | [TTF](fonts/polar-shui-chao.ttf) | [WOFF2](fonts/polar-shui-chao.woff2) |
| 楷书 | polar-shui-kai   | [TTF](fonts/polar-shui-kai.ttf)  | [WOFF2](fonts/polar-shui-kai.woff2)  |

## “泐睢”的水书字形

《汉水词典》第 183 页给“水书”整词注音为 **le¹ sui³**。其中 *le¹* 表示“书、文字”，*sui³* 是水族的自称。下表取韦宗林《释读旁落的文明：水族文字研究》字表第 249 条「书」和第 266 条「睢」分字展示。第 248 条另收「濉」形。两字连写作“泐睢”仍待原文佐证。[国家图书馆“中国记忆”《水书》](https://memory.nlc.cn/topic/resource/85) · [韦宗林字表对照，第 290–291 页](https://www.unicode.org/wg2/docs/n4956-Shuishu-repertoire.pdf#page=290)

| 音节与字义 | Polar-shui 原体 | polar-shui-chao 行草 | polar-shui-kai 楷书 |
| --- | --- | --- | --- |
| 泐 · *le¹* · 书 | <img src="figures/wzl-249-book-polar-shui.png" width="104" alt="书，Polar-shui 原体校样"> | <img src="figures/wzl-249-book-polar-shui-chao.png" width="104" alt="书，行草校样"> | <img src="figures/wzl-249-book-polar-shui-kai.png" width="104" alt="书，楷书校样"> |
| 睢 · *sui³* · 水族 | <img src="figures/wzl-266-sui-polar-shui.png" width="104" alt="水族，Polar-shui 原体校样"> | <img src="figures/wzl-266-sui-polar-shui-chao.png" width="104" alt="水族，行草校样"> | <img src="figures/wzl-266-sui-polar-shui-kai.png" width="104" alt="水族，楷书校样"> |

这两个义项在 Polar-shui 3.0 中尚无正式字码。六幅图使用按字表重绘的两份字稿，在三款字体的临时校样中排印。每行采用相同的字号和基线，便于对照笔画。[校样生成脚本](polar_shui/name_specimens.py)

## 第一次使用

1. 在 Windows 或 macOS 双击所需 TTF 并选择安装。Linux 可将 TTF 放入 `~/.local/share/fonts/` 后运行 `fc-cache -f`。
2. 在文字编辑器中选择对应字体。用水语输入法的 **Polar 水书** 模式输入中文并选字，或从 [encoding.tsv](encoding.tsv) 的 `character` 列复制一个水书字符。键入汉字“春”与输入水书的“春”会得到不同的字符。
3. 在已有文档中选中水书文字并切换三种书体即可比较字样。交换纯文本时，请一起注明 **Polar-shui 3.0 / UTF-8**。收件人需要能显示这些私用码的字体，否则可能看到方框。

## 在网页中使用

将 [fonts.css](fonts.css) 和完整的 `fonts/` 目录放在同一级。下面一行用楷书显示水书的“春夏秋冬”。把类名改为 `polar-shui` 或 `polar-shui-chao`，即可换用原体或行草。

```html
<link rel="stylesheet" href="fonts.css" />
<span class="polar-shui-kai" style="font-size: 64px">󰀛󰀜󰀝󰀞</span>
```

下载本目录后，在目录内运行 `python3 -m http.server 8000 --bind 127.0.0.1`，再用浏览器打开 `http://127.0.0.1:8000/specimen.html`。预览页同时显示三款书体，可直接选中并复制水书。

## Polar-shui code 如何编码

每个登记字形有一个永久编号 `PS-nnnnnn`，末尾六位是从 1 起算的**十进制**序号。它对应的码位为 `0xF0000 + 序号 − 1`。本版从 `PS-000001 / U+F0000` 排至 `PS-001835 / U+F072A`，位于 Unicode 第 15 平面的补充私用区 A。字义由项目的编码表约定。新字形在末尾追加，既有编号保持稳定。一个汉义可以有多个水书字形，选用异体时请保留该字形自己的编号。[Unicode 私用区说明](https://www.unicode.org/faq/private_use.html)

| 汉义 | 永久编号  | Polar 码位 | WSF 1.000 编号 | WSF 码位 |
| ---- | --------- | ---------- | -------------- | -------- |
| 春   | PS-000028 | U+F001B    | WSF-243        | U+E0F2   |
| 夏   | PS-000029 | U+F001C    | WSF-315        | U+E13A   |
| 秋   | PS-000030 | U+F001D    | WSF-307        | U+E132   |
| 冬   | PS-000031 | U+F001E    | WSF-135        | U+E086   |

[encoding.tsv](encoding.tsv) 使用 UTF-8，以制表符分列。每行依次是永久编号、Polar 码位、可复制的字符、WSF 编号、WSF 码位。后两列有值的 471 行是兼容映射，其余 1,364 行留空。WSF 码位按 `0xE000 + WSF序号 − 1` 计算，范围为 `U+E000–U+E1D6`。**WSF 序号与 Polar 序号须查表对应**。例如两个“春”的码位在本字体中显示同一字形，纯文本比较时却是不同的字符。

Python 示例将已知采用 WSF 的旧文本转为 Polar，并保留其他字符。反向转换时，仅转换表中有 WSF 对应项的字符。请先确认旧文本使用的是 WSF，其他私用区字体也可能占用同一段码位。

```python
import csv

with open("encoding.tsv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f, delimiter="\t"))
wsf_to_polar = {
    int(row["wsf_code"][2:], 16): ord(row["character"])
    for row in rows if row["wsf_code"]
}
spring = chr(0xE0F2).translate(wsf_to_polar)
assert spring == chr(0xF001B)
polar_to_wsf = {polar: wsf for wsf, polar in wsf_to_polar.items()}
assert spring.translate(polar_to_wsf) == chr(0xE0F2)
```

JavaScript 中可用 `String.fromCodePoint(0xF001B)` 生成“春”，用 `text.codePointAt(0)` 读取码位。逐字处理可使用 `for (const ch of text)`。一个 Polar 字符在 UTF-16 中占两个代码单元。

## 编辑、重建与校验

原体 TTF 含可编辑的 TrueType 二次曲线，可用 FontForge 打开。随包提供行草与楷书的生成代码。在本目录用 Python 3.12 运行以下命令，生成的两套 TTF 和 WOFF2 会写入 `build/`。

```sh
python -m pip install -r requirements.txt
python -m polar_shui.calligraphy fonts/Polar-shui.ttf build/
```

在 Linux 上运行 `sha256sum -c SHA256SUMS`，在 macOS 上运行 `shasum -a 256 -c SHA256SUMS`，可校验本包文件。套装版本为 3.0，原体内部版本为 3.000，行草与楷书的内部版本为 1.000。

## 致谢与许可

感谢传承、抄录和讲解水书的水书先生、水族社区成员，以及参与译注、编纂和字符整理的各位作者。[致谢与参考文献](ACKNOWLEDGMENTS.md)

我们开发的 Polar-shui 字体软件采用 **SIL Open Font License 1.1（OFL）**。项目文档和编码表的原创部分采用 CC BY 4.0，示例与书体生成代码采用 MIT。[字体许可全文](licenses/OFL-1.1.txt) · [各文件的许可说明](LICENSE.md)
