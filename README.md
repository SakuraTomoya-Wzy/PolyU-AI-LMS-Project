# 学习管理系统 (LMS)

> COMP5241 小组项目 - Team 6

一个基于 Vue 3 + FastAPI 的全栈学习管理系统，支持管理员、教师、学生三种角色，涵盖课程管理、作业提交、测验考核、AI 辅助等核心功能。

---

## 技术栈

| 层级 | 技术 |
|------|------|
| 前端 | Vue 3.4 · Vite 6 · Pinia · Vue Router · Axios |
| 后端 | Python 3 · FastAPI · Uvicorn · SQLAlchemy |
| 数据库 | PostgreSQL 17 |
| 文件存储 | AWS S3 (Boto3) |
| 认证 | JWT (PyJWT) |
| AI | OpenAI API |

---

## 功能概览

### 角色权限
- **管理员**：用户管理、系统配置
- **教师**：创建课程、发布作业/测验、批改评分、查看学情
- **学生**：选课、提交作业、参与测验、查看成绩

### 核心模块
- 用户注册/登录，基于角色的访问控制
- 课程创建与管理（按周组织内容）
- 作业发布、文件上传提交、批改与反馈
- 多选题测验系统，支持自动评分
- 课程资料管理（PDF、Word、PPT、Excel、图片）
- 笔记/批注、问卷调查、词云分析
- 排行榜、成绩报告生成

---

## 项目结构

```
groupproject-team_6-main/
├── frontend/               # Vue 3 前端
│   ├── src/
│   │   ├── router/         # 路由配置
│   │   ├── stores/         # Pinia 状态管理
│   │   └── views/          # 页面组件
│   │       ├── admin/      # 管理员页面
│   │       ├── teacher/    # 教师页面
│   │       └── student/    # 学生页面
│   ├── vite.config.js
│   └── package.json
└── backend/                # FastAPI 后端（三层架构）
    ├── controller/         # REST API 路由层
    ├── service/            # 业务逻辑层
    ├── dao/                # 数据访问层
    ├── model/              # SQLAlchemy ORM 模型
    ├── schema/             # Pydantic 数据校验
    ├── utils/              # 工具函数（AI、OSS等）
    ├── main.py             # 入口文件
    ├── database.py         # 数据库连接配置
    └── requirements.txt
```

---

## 快速开始

### 前置要求
- Node.js 18+
- Python 3.10+
- PostgreSQL 17

### 1. 克隆项目

```bash
git clone <repository-url>
cd groupproject-team_6-main
```

### 2. 配置环境变量

在 `backend/` 目录下创建 `.env` 文件：

```env
DATABASE_URL=postgresql://用户名:密码@localhost:5432/数据库名
JWT_SECRET=your_jwt_secret_key
AWS_ACCESS_KEY_ID=your_aws_key          # 可选，用于文件存储
AWS_SECRET_ACCESS_KEY=your_aws_secret   # 可选
OPENAI_API_KEY=your_openai_key          # 可选，用于 AI 功能
```

### 3. 启动后端

```bash
cd backend
python -m venv venv

# macOS / Linux
source venv/bin/activate

# Windows
venv\Scripts\activate

pip install -r requirements.txt
python main.py
```

后端默认运行在 `http://localhost:44333`

### 4. 启动前端

```bash
cd frontend
npm install
npm run dev
```

前端默认运行在 `http://localhost:3000`，API 请求自动代理到后端。

---

## 开发规范

- 文件名/函数名：`snake_case`
- 类名：`PascalCase`
- 后端遵循三层架构：Controller（路由） → Service（业务逻辑） → DAO（数据库操作）
- Controller 层只处理 HTTP 请求/响应，不包含业务逻辑
- 新增依赖后执行 `pip freeze > requirements.txt` 更新依赖文件

---

## License

[MIT](LICENSE.md)
