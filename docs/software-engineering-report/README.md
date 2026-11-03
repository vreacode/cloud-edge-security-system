# Go2-CAPS 软件工程报告交付

本目录包含需求分析与架构设计成果。基线与证据边界见 [Project_Status.md](Project_Status.md)。旧文档保留，应用源码未被修改。

## 阅读入口

- [正式报告 PDF](Go2_CAPS_Software_Engineering_Report.pdf)：LaTeX 编译，23 页。
- [LaTeX 主文件](Go2_CAPS_Software_Engineering_Report.tex)：可编辑源文件。
- [Word 报告](Go2_CAPS_Software_Engineering_Report.docx)：使用相同正文和图件生成的可编辑版本。
- [diagrams/](diagrams/)：12 份 PlantUML 源图及 PNG/SVG 导出。
- [Architecture_Decisions.md](Architecture_Decisions.md)：架构比较与取舍。
- [Presentation_Notes.md](Presentation_Notes.md)：课堂讲稿与问答。
- [Project_Status.md](Project_Status.md)：真实进度与可勾选待办。
- [Sources.md](Sources.md)：来源、复用与旧编号迁移。
- [Verification.md](Verification.md)：实际构建、页面检查和局限。

## 重新构建

依赖 Python 3、python-docx、Pillow、Java 17、PlantUML 1.2026.9，以及 XeLaTeX 或 Tectonic。源码可读，不包含机器人业务程序或模型权重。

1. 在 `diagrams/` 中使用本地 PlantUML 分别导出 PNG 和 SVG：

   `java -Djava.awt.headless=true -jar /path/to/plantuml.jar -charset UTF-8 -tpng '*.puml'`

   `java -Djava.awt.headless=true -jar /path/to/plantuml.jar -charset UTF-8 -tsvg '*.puml'`

2. 在本目录运行 `python3 scripts/build_report.py`，根据 `scripts/report_content.py` 同时生成 DOCX 和 TEX。
3. 运行 `xelatex -interaction=nonstopmode -halt-on-error Go2_CAPS_Software_Engineering_Report.tex`；或运行 `tectonic Go2_CAPS_Software_Engineering_Report.tex`。
4. 对 DOCX 单独转换和检查，排版结果可能与 LaTeX 页数略有差异。正式 PDF 以 TEX 编译结果为准。

LaTeX 当前字体为 macOS 的 Songti SC、Heiti SC、Times New Roman。其他系统可在导言区改用已安装的宋体、黑体或 Noto CJK 字体。PNG 为 Word 兼容格式，SVG 可用于无损缩放。

只需改 LaTeX 时可直接编辑 TEX 编译；重新运行生成器会依据 `report_content.py` 再生成 TEX。要长期保持 Word 和 PDF 同步，请修改内容源后重新生成。

## 版本与状态

本次文档中的性能数字均为建议验收指标，未提供实际系统性能结论。封面的成员、专业、班级和教师保持空白，需填写真实信息。

旧报告正文没有作为程序实现证据。所有新图为设计模型，不是系统运行截图。
