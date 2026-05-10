from fastapi import FastAPI
import uvicorn
import logging

from controller import user_controller
from controller import hello_controller
from controller import oss_controller
from controller import ai_controller
from controller import class_controller
from controller import class_stu_controller
from controller import course_controller
from controller import week_controller
from controller import assign_controller
from controller import submit_survey_controller
from controller import activity_date_controller
from controller import note_controller

app = FastAPI()

app.include_router(hello_controller.router) 
app.include_router(ai_controller.router)
app.include_router(class_stu_controller.router)
app.include_router(user_controller.router)
app.include_router(oss_controller.router)
app.include_router(class_controller.router)
app.include_router(course_controller.router)
app.include_router(week_controller.router)
app.include_router(assign_controller.router)
app.include_router(submit_survey_controller.router)
app.include_router(activity_date_controller.router)
app.include_router(note_controller.router)


if __name__ == "__main__":
    logging.getLogger("watchfiles.main").setLevel(logging.WARNING)
    uvicorn.run(
        "main:app",                # 使用字符串引用模块:变量，最稳妥
        host="0.0.0.0",          # 只监听本机（真·本机，之前 0.0.0.0 是对外可访问）
        port=44333,
        reload=True,               # 开发环境用自动重载
        # 只监听代码目录，避免监听整个项目导致无限触发
        reload_dirs=["./"],  # 按你的项目结构改，比如只写 ["./"]
        # 排除一些会频繁变化的目录和文件
        reload_excludes=[
            "*/__pycache__/*",
            "*.pyc",
            "*.log",
            "./log",
            "*/.git/*",
            "*/venv/*",
            "*/.venv/*",
        ],
        log_level="info",          # debug 改成 info，减少噪音
        access_log=True,
        workers=1,                 # reload=True 时必须为 1
    )