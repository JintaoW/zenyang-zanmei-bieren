# 怎样赞美别人

在线阅读：<https://zenyang-zanmei-bieren.readthedocs.io/>

《怎样赞美别人》全文整理本。原书由李刚主编（封面、扉页署理纲、义菊），理纲、义菊、高富峰、薛凯、李毅著，中国文联出版公司 1999 年 2 月第 2 版第 1 次印刷，ISBN 7-5059-2807-4，属「JR 人际自助丛书」。

## 这是什么

原书早已绝版，市面难寻。这里是一份由扫描件逐页识别、人工校对的电子整理本，同时提供网页版与可打印的离线 PDF。

- **网页版**：MkDocs + Material 构建，带中文分词搜索（jieba 自定义词典收录书内专名），可全文检索
- **离线 PDF**：ISO B5 开本（176×250mm），仿宋正文，含目次页码、两级书签与元数据，可直接打印装订
- **整理勘误**：整理过程中发现的 101 处原书署名、排印疑误与用字差异，单列一表，正文一律照原样保留

原书正文约 17.4 万字，十二章；正文前有内容提要、采访辑录与名人案例辑录，另立「卷首」一页。原书所附人物头像只作装饰，整理时一律舍弃，图旁文字按阅读顺序并入正文。

## 整理原则

只做还原，不做改写。

1. 文字、标点、分行一仍其旧，不润色、不缩写、不补写
2. 原书自身的错字、病句、标点异常一律保留，只记入[整理勘误](errata.md)，不改正文
3. 仅订正扫描识别过程中产生的明显字形错误，逐条比对原书扫描图后留档
4. 判定疑误以整句语义为准，不凭字形相近或今日用语习惯断案
5. 并列成分间顿号、逗号混用一类纯排版问题按现行标点规范统一，不动文字

## 目录结构

```
docs/            站点正文（Markdown）
  index.md       首页与出版信息
  frontmatter.md 卷首：内容提要、采访辑录、名人案例
  preface.md     序言
  ch01.md … ch12.md  十二章正文
  errata.md      整理勘误（由根目录 errata.md 生成）
  files/         离线阅读版 PDF
  stylesheets/   阅读版式
tools/           识别、结构化、机检、PDF 生成脚本
errata.md        整理勘误底稿
mkdocs.yml       站点配置
requirements.txt 依赖清单
```

## 本地构建

需要 Python 3.13。

```bash
python -m venv .venv
.venv/Scripts/pip install -r requirements.txt   # Windows
# source .venv/bin/activate && pip install -r requirements.txt   # macOS / Linux

mkdocs serve      # 本地预览 http://127.0.0.1:8000
mkdocs build      # 生成静态站点到 site/
```

`tools/` 下的脚本用于从原书扫描件重建文本与 PDF；其依赖（rapidocr、onnxruntime、pypdf 等）已一并列入 `requirements.txt`，但只在重建时需要，构建站点不必运行这些脚本。

## 许可

整理成果采用 [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.zh-hans) 许可：可自由复制、发行，须署名、非商业、禁止演绎。原书文字著作权归原权利人所有，详见 [LICENSE](LICENSE)。
