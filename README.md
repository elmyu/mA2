# Mini BME-Hub 医疗设备管理简易平台

这是一个基于 Vue 3 + Flask + SQLite 的医疗设备与生理数据管理平台，覆盖医生、患者、管理员三种角色的权限隔离。项目内容包括患者健康档案、医生设备台账与预约、管理员用户管理和设备维护等核心业务，并支持 CSV 生理数据上传和信号图表展示。

## 项目结构

```text
AI_T1/
├── backend/               # Flask 后端
│   ├── app/               # 模型、服务、路由
│   ├── data/              # SQLite 数据目录
│   ├── uploads/           # 上传的 CSV 文件目录
│   ├── config.py          # 配置文件
│   ├── run.py             # 启动入口
│   ├── seed.py            # 初始化演示数据
│   └── requirements.txt   # Python 依赖
├── frontend/              # Vue 3 前端
│   ├── src/               # 源代码
│   ├── package.json       # 前端依赖
│   └── vite.config.js
├── design/                # 设计简报与接口设计
├── deploy/                # Docker 配置样例
├── docs/                  # 文档与截图目录（预留）
├── .gitignore             # 忽略文件
├── majorAssignmentRequirements.docx
└── README.md
```

## 运行方式

### 一键启动（推荐）

```powershell
cd D:\AISpace\ProjectALL\majorAssignment\TRY\AI_T1
powershell -ExecutionPolicy Bypass -File .\scripts\start-dev.ps1
```

### 手动启动

#### 1. 启动后端

```powershell
cd D:\AISpace\ProjectALL\majorAssignment\TRY\AI_T1\backend
python run.py
```

后端默认监听 `http://127.0.0.1:5002`。

#### 2. 启动前端

```powershell
cd D:\AISpace\ProjectALL\majorAssignment\TRY\AI_T1\frontend
npm install
npm run dev -- --host 0.0.0.0 --port 4177
```

前端访问地址：`http://127.0.0.1:4177`。

### 登录入口

访问 `http://127.0.0.1:4177/#/login` 进入登录页。

## 默认演示账号

| 角色 | 用户名 | 密码 |
| --- | --- | --- |
| 患者 | patient1 | patient123 |
| 医生 | doctor1 | doctor123 |
| 管理员 | admin | admin123 |

## 主要功能

- 患者：健康档案、病历查看、CSV 上传、医生时间查看
- 医生：患者信息调阅、设备看板、预约冲突检测、预约日志
- 管理员：用户管理、设备维护、状态更新与删除
- 其他：示例数据初始化、Flask API、ECharts 波形展示

## 设计简报

- E-R 图与接口设计：`design/er-diagram.md`
- 接口清单：`design/api-design.md`

## 备注

- 代码按照模块化方式组织，便于扩展和维护。
- 前端与后端通过 Axios + Flask API 交互，满足全栈闭环要求。
- 本项目采用 SQLite 作为默认数据库，便于本地开发和演示。
