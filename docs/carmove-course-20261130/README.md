# CarMove 软件工程实验报告：公开参考版

日期：2026-11-30。按照实验指导书“需求、设计、实现、测试、总结”组织，补入组件基本路径记录、真实网页八检查点及测试结论。该文件仍为课程报告工作稿，本地版已填六人成员和封面信息，个人总结核对稿及互评分值待小组确认；已补充本机模拟事件经HTTP形成告警并读回的C01记录，独立云端AI及真实跨机器联调仍未覆盖。

- [公开版 PDF](CarMove_Course_Report_Public.pdf)
- [可编辑 LaTeX 主文件](main.tex)，章节位于 `sections/`，代码摘录位于 `code/`，矢量图源位于 `figures/`。
- [测试结果摘要](results-summary.json)
- [隔离实验源码与运行入口](https://github.com/vreacode/carmove/tree/course-20261130-testing/course-experiments/carmove-20261130)

## 公开版与本地证据

公开版省略所有现场照片、真实抓拍、终端截图、原始日志、账号配置、录屏和本地证据绑定清单，用占位框标出省略的图。图注和实测数字保留以解释报告；原件由使用者本地保存。公开版页数可能与完整报告不同，不作为原始证据替代品。没有上传课件或实验指导书原件。

当前测试结论：用户执行3项阈值边界、8项存储、7条基本路径和1条含8检查点的真实网页流程。前两次网页失败属于测试设计问题，修正后回归通过；不把失败抹掉，也不把有限场景通过写成系统不存在缺陷。组件测试使用合成输入和临时数据库；新增C01仅为同机模拟链路，不能证明模型识别准确率或真实云端联调。

## 编译

安装包含 XeLaTeX、latexmk、ctex、listings 等包的 TeX 发行版。字体优先宋体、黑体，缺省回退 Fandol；英文优先 Times New Roman / Consolas。

Windows PowerShell：`powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\build.ps1`。
Linux / macOS：`latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir=build main.tex`。

本次只编译与核查发布材料，没有代替使用者重跑正式测试。

发布文本统一 LF，并清理检测器摘录的行尾空格；代码摘录仅用于解释报告，不是独立运行包。可运行实验模块与对应源码哈希见 CarMove 仓库。

## C01本机模拟链路（用户已执行）

已准备[一条模拟边缘事件到本机模拟云端告警的脚本](https://github.com/vreacode/carmove/tree/course-20261130-testing/course-experiments/carmove-20261130/edge-cloud-demo)。用户2026-11-30 14:18执行通过：HTTP 200，1条告警，字段与编号关系一致，单次31.186 ms（本次目标2000 ms），退出码0。已核对本地原始记录并补入PDF；原始日志、数据库与截图不公开。该实验不等同于跨机器或公网云端AI验收。

六人成员分工及每人200—400字总结核对稿已补充；公开版仅用成员编号，姓名、学号、具体班级和教师信息留在本地完整报告，互评分值已按提交核查与实际分工形成建议稿，待小组确认。

图件已精简：边界值终端截图缩小随正文；控制流图改为黑白并移除附注；历史录像回放截图及对应描述删除。互评建议保留核查口径，提交次数不直接换算为工作量。
