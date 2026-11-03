# 来源与复用记录

核查日期：2026-11-03。仓库基线：`82994a0c54c0af2bc33fb54a1a5fe8e452c01fce`。

## 仓库来源

- R1：[项目 README](../../README.md)、[原项目计划](../project-plan.md)。复用课题、角色分工和业务范围框架。原计划未纳入自主导航，本次按用户最新要求将路径点自主巡检纳入设计。
- R2：[用户需求分析](../用户需求分析.docx)。复用自主巡逻、人员闯入检测、任务下发、历史记录和离线补传目标。
- R3：[既有需求说明书](../report/项目需求分析说明书.pdf)，42 页。复用任务/路线版本、边缘检测、事件唯一编号和补传思路。

R3 中提及的 `docs/rose_model/安防系统.mdl` 和 `docs/img/` 未在基线找到。其“板载实测 15 FPS”“推理 45 ms”“WiFi 实测成功率”等表述未附原始日志，本报告不将其作为实际结果。未复用不具证据的预实验拟合、续航、算力规格、自动回桩等结论。

新报告 UC 编号与旧文档重新划分，不能混用：旧 F1/F2/F5 → FR-07；F3/F4 → FR-03/04；F6 → FR-08/15；F7 → FR-02/04；F8 → FR-13；F9 → FR-05/06；F10 → FR-09/10；F11 → FR-01/02。

## 官方技术资料

- R4：[ROS 官方 Foxy 结束支持公告](https://discourse.ros.org/t/new-packages-for-foxy-fitzroy-2023-06-20/32039)。用于固定旧环境兼容性与维护风险，不作为自动升级授权。
- R5：[Nav2 官方 Waypoint Follower](https://ros-navigation.github.io/mkdocs.nav2.org/rolling/configuration_and_development/configuration_guide/core_servers/waypoint_follower/)。仅用于路径点跟随的概念参考，页面为较新版本；Foxy 的实际接口以部署版本核验。
- R6：[Unitree 官方 unitree_ros2](https://github.com/unitreerobotics/unitree_ros2)。用于 Go2 ROS 适配与版本验证的参考，不证明当前机器人已联通。
- R7：[OASIS MQTT 3.1.1 标准](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)，4.3.2 QoS 1。用于至少一次投递、重复消息及应用层幂等设计。

硬件 Go2edu-U4、XT16、D455i 和 Ubuntu/ROS/Nav2 基础来自用户本次提供的信息，尚无实物清单或终端输出。不得从文档存在推导设备集成已完成。

## 图件复用决定

旧 PDF 的用例图将机器人与相机作为参与者，与本次系统边界要求不一致；旧图缺少可编辑源文件。因此复用业务含义，规范化重建中文 PlantUML，保留旧文档不覆盖。

本次 12 张图均由本地 PlantUML 1.2026.9 绘制，图形不是运行截图。源代码见 diagrams/*.puml。报告双格式复用同一组图片与正文数据源。
