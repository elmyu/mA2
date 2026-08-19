# 最终交付说明 — Mini BME-Hub

版本：1.0
日期：2026-08-19

概述
----
Mini BME-Hub 是一个用于医疗设备与生理信号管理的简易平台，提供患者、医生、管理员三角色的权限隔离与日常管理功能。前端基于 Vue 3 + Vite + Element Plus，后端基于 Flask + SQLite，采用 ECharts 做生理信号可视化。

核心亮点
----
- 三角色（patient / doctor / admin）完整的演示账号与权限流
- 患者：查看健康档案、CSV 上传生理数据、波形可视化
- 医生：患者记录调阅、设备台账、预约创建与日志
- 管理员：用户管理、设备管理（新增/删除/状态）
- 轻量化部署（一键启动脚本）与本地 SQLite 演示数据
- 视觉风格：绿色简约医疗管理仪表盘，参考项目风格但独立实现

项目文件位置
----
- 根目录：README.md（项目概览与运行说明）
- 前端：frontend/（Vue 3 源码、样式和视图）
- 后端：backend/（Flask 源码、数据与上传目录）
- 脚本：scripts/start-dev.ps1（Windows 环境一键启动）
- 文档：docs/（本文件及演示说明）

演示与运行
----
推荐环境：Windows 10/11 或等效，已安装 Python 3.8+、Node.js 16+。

1) 启动（推荐一键）

```powershell
cd D:\AISpace\ProjectALL\majorAssignment\TRY\AI_T1
powershell -ExecutionPolicy Bypass -File .\scripts\start-dev.ps1
```

2) 手动启动
- 后端：
  - cd backend
  - python run.py
- 前端：
  - cd frontend
  - npm install
  - npm run dev -- --host 0.0.0.0 --port 4177

前端入口： http://127.0.0.1:4177/#/login

默认演示账号
----
- 患者： patient1 / patient123
- 医生： doctor1 / doctor123
- 管理员： admin / admin123

建议的演示流程
----
1. 打开登录页面，分别用三种角色登录，展示不同的侧边导航与页面。
2. 患者视角：上传一份 CSV（示例已在 backend/uploads/），查看波形图与记录表格。
3. 医生视角：查看患者记录、在设备预约区创建预约、查看设备台账和预约日志。
4. 管理员视角：新增一个用户或设备，删除一个设备，展示实时刷新效果。

推荐截图清单（便于报告）
----
- 登录页（带角色切换）
- 患者首页：卡片统计 + 波形图 + 上传区
- 医生首页：卡片统计 + 患者表格 + 设备台账
- 管理员首页：用户管理表格 + 设备管理表格
- 上传后端目录截图：backend/uploads/（展示上传文件）

开发与扩展建议
----
- 安全：当前演示使用明文密码与简单会话，生产应使用 HTTPS、JWT 或 OAuth 并加密存储密码
- 数据：可替换 SQLite 为 PostgreSQL 并增加迁移脚本
- 信号处理：目前波形以 CSV 简易展示，可接入专业的 ECG/PPG 解析库进行特征提取
- 部署：提供 Dockerfile 与 docker-compose，可将前后端容器化，便于远程演示

交付清单
----
- 源码：frontend/ 及 backend/
- 演示数据：backend/data/*.db（已 .gitignore，但可按需导出）
- 上传样例：backend/uploads/
- 一键启动脚本：scripts/start-dev.ps1
- 文档：README.md、docs/final-delivery.md、design/*

联系方式与后续
----
如需把本项目打包为压缩包、生成演示视频或按学校、课程要求输出特定格式（如 PPT、代码说明文档），可以继续指示，本次交付将基于当前目录做进一步整理与导出。
