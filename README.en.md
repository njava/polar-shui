# 泐睢字藏 · Polar-shui fonts for the Sui script

[中文](README.md) · [The Sui script and its manuscript tradition](BACKGROUND.en.md) · [Specimen](specimen.html) · [Character map](encoding.tsv) · [Acknowledgments](ACKNOWLEDGMENTS.md) · [Licensing](LICENSE.md)

Polar-shui is a collection of fonts and a character map for Shuishu (水书), the traditional script of the Sui people (水族) of Guizhou, China. The Chinese project name pairs 泐睢, the Sui name for the script, with 字藏, a collection of written forms. In Mandarin, 泐 is pronounced *lè* and 睢 is pronounced *suī*.

Polar-shui 3.0 includes **1,835 individually encoded Sui script forms** in three typefaces. All three share the same Polar character map and support the 471 legacy WSF 1.000 codes. You can change the typeface without converting the text.

| Design | Family in the font menu | Desktop | Web |
| --- | --- | --- | --- |
| Original | Polar-shui | [TTF](fonts/Polar-shui.ttf) | [WOFF2](fonts/Polar-shui.woff2) |
| Running cursive | polar-shui-chao | [TTF](fonts/polar-shui-chao.ttf) | [WOFF2](fonts/polar-shui-chao.woff2) |
| Regular brush script | polar-shui-kai | [TTF](fonts/polar-shui-kai.ttf) | [WOFF2](fonts/polar-shui-kai.woff2) |

## Sui signs for the two parts of 泐睢

The *Chinese–Sui Dictionary* (《汉水词典》, p. 183) gives **le¹ sui³** for the name of the script. The first syllable means “book” or “writing,” and the second is the Sui people’s name for themselves. The table shows two individual entries from Wei Zonglin’s glossary, no. 249 书 “book” and no. 266 睢 “Sui people.” No. 248 gives another form under 濉. A manuscript example of the two signs written together as *le¹ sui³* has yet to be identified. [National Library of China, “Shuishu”](https://memory.nlc.cn/topic/resource/85) · [Wei’s glossary in the comparative repertoire, pp. 290–291](https://www.unicode.org/wg2/docs/n4956-Shuishu-repertoire.pdf#page=290)

| Syllable and meaning | Polar-shui (original) | polar-shui-chao (running cursive) | polar-shui-kai (regular brush) |
| --- | --- | --- | --- |
| 泐 · *le¹* · book | <img src="figures/wzl-249-book-polar-shui.png" width="104" alt="Book, original face proof"> | <img src="figures/wzl-249-book-polar-shui-chao.png" width="104" alt="Book, running cursive proof"> | <img src="figures/wzl-249-book-polar-shui-kai.png" width="104" alt="Book, regular brush proof"> |
| 睢 · *sui³* · Sui people | <img src="figures/wzl-266-sui-polar-shui.png" width="104" alt="Sui people, original face proof"> | <img src="figures/wzl-266-sui-polar-shui-chao.png" width="104" alt="Sui people, running cursive proof"> | <img src="figures/wzl-266-sui-polar-shui-kai.png" width="104" alt="Sui people, regular brush proof"> |

These two glossary entries have no registered code points in Polar-shui 3.0. The six specimens were typeset from temporary proof copies of the three fonts, using the same two glossary drawings as masters. All six share a type size and baseline for comparison. [Specimen generator](polar_shui/name_specimens.py)

## Try the fonts

1. On Windows or macOS, double-click a TTF and choose Install. On Linux, copy the TTF to `~/.local/share/fonts/` and run `fc-cache -f`.
2. Select the family in your editor. In the Sui input method, use the **Polar 水书** mode to look up and select a Sui character by its Chinese meaning. You can also copy a character from the `character` column of the [map](encoding.tsv). Typing the Chinese character 春 directly produces the Han character for “spring.”
3. Select your Sui text and switch families to compare the three designs. When sharing plain text, identify the encoding as **Polar-shui 3.0 / UTF-8**. A reader needs a font that implements the same private-use mapping to see the characters.

## Use on the web

Place [fonts.css](fonts.css) next to the entire `fonts/` directory. This example displays “spring, summer, autumn, winter” in the regular brush style. Use the class `polar-shui` for the original or `polar-shui-chao` for running cursive.

```html
<link rel="stylesheet" href="fonts.css">
<span class="polar-shui-kai" style="font-size: 64px">&#xF001B;&#xF001C;&#xF001D;&#xF001E;</span>
```

To view and copy the same sample in all three typefaces, download this directory, run `python3 -m http.server 8000 --bind 127.0.0.1` inside it and open `http://127.0.0.1:8000/specimen.html` in your browser.

## How Polar-shui code works

Each registered form has a permanent ID of the form `PS-nnnnnn`. The six digits give a **decimal** serial number starting at 1. Its code point is `0xF0000 + serial − 1`. Edition 3.0 runs from `PS-000001 / U+F0000` through `PS-001835 / U+F072A` in Unicode Supplementary Private Use Area-A on Plane 15. This project defines what the code points mean. New forms receive new numbers at the end of the register. Existing IDs stay stable. Several written forms can share a meaning, so preserve the ID of the form you intend to use. [Unicode private-use FAQ](https://www.unicode.org/faq/private_use.html)

| Meaning | Permanent ID | Polar code point | WSF 1.000 ID | WSF code point |
| --- | --- | --- | --- | --- |
| Spring 春 | PS-000028 | U+F001B | WSF-243 | U+E0F2 |
| Summer 夏 | PS-000029 | U+F001C | WSF-315 | U+E13A |
| Autumn 秋 | PS-000030 | U+F001D | WSF-307 | U+E132 |
| Winter 冬 | PS-000031 | U+F001E | WSF-135 | U+E086 |

[encoding.tsv](encoding.tsv) is a UTF-8 tab-separated file. Its columns hold the permanent ID, Polar code point, literal character, WSF ID and WSF code point. The two WSF columns identify 471 aliases and are empty for the other 1,364 forms. WSF uses `0xE000 + WSF serial − 1` in the range `U+E000–U+E1D6`. **Look up the relation between a WSF serial and a Polar serial in the table.** The two codes for “spring” display the same glyph in these fonts but compare as different characters in plain text.

This Python example converts known WSF input to Polar and leaves other characters intact. The reverse map converts only forms that have a WSF alias. Check the encoding of legacy text first, as other private-use fonts can assign different characters to the same code points.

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

In JavaScript, use `String.fromCodePoint(0xF001B)` to create “spring” and `text.codePointAt(0)` to read a code point. Iterate with `for (const ch of text)`. Each Polar character occupies two UTF-16 code units.

## Edit, rebuild and verify

The original TTF contains editable TrueType quadratic outlines and can be opened in FontForge. The package includes the code for the running cursive and regular brush designs. Run these commands with Python 3.12 from this directory to write both TTF and WOFF2 pairs into `build/`.

```sh
python -m pip install -r requirements.txt
python -m polar_shui.calligraphy fonts/Polar-shui.ttf build/
```

To verify the files, run `sha256sum -c SHA256SUMS` on Linux or `shasum -a 256 -c SHA256SUMS` on macOS. The package edition is 3.0. The original face reports version 3.000 internally, and each brush face reports 1.000.

## Acknowledgments and licensing

We thank the Sui communities and manuscript specialists who preserve, copy and teach the script, and the authors, translators and editors who have made it accessible to readers. [Acknowledgments and bibliography](ACKNOWLEDGMENTS.md)

We release the Polar-shui font software we develop under the **SIL Open Font License 1.1 (OFL)**. CC BY 4.0 covers our original documentation and character-map contributions. MIT covers the examples and brush-style build code. [Font license](licenses/OFL-1.1.txt) · [License scope](LICENSE.md)
