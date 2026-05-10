import os
from dotenv import load_dotenv
import openai
import requests
from schema.ai import (
    ChatInContext,
    FileUrl,
    GenerateNote,
    GenerateSurvey,
    TwoFileUrls,
    GenerateAssignment,
)
import io
from typing import Optional
from oss_utils import create_presigned_url
import logging
import json
import re

# 配置日志
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# 加载环境变量
load_dotenv()

key = os.getenv("POE_API_KEY")
url = os.getenv("POE_BASE_URL")
model = "Claude-Haiku-4.5"
model2 = "Claude-Sonnet-4.5"


def chat_to_ai(content: str) -> str:
    client = openai.OpenAI(
        api_key=key,
        base_url=url,
    )
    chat = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": content}],
    )
    return chat.choices[0].message.content


def chat_to_ai_incontext(messages: ChatInContext) -> list[dict[str, str]]:
    client = openai.OpenAI(
        api_key=key,
        base_url=url,
    )
    chat = client.chat.completions.create(
        model=model,
        messages=messages.messages,
    )
    return chat.choices


def extract_text_from_file(file_content: bytes, file_extension: str) -> Optional[str]:
    """从不同类型的文件中提取文本内容"""
    try:
        if file_extension in [
            ".txt",
            ".md",
            ".py",
            ".js",
            ".html",
            ".css",
            ".json",
            ".xml",
        ]:
            # 文本文件
            return file_content.decode("utf-8", errors="ignore")

        elif file_extension == ".pdf":
            # PDF文件
            try:
                import PyPDF2

                pdf_file = io.BytesIO(file_content)
                pdf_reader = PyPDF2.PdfReader(pdf_file)
                text = ""
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
                return text
            except ImportError:
                return "错误: 需要安装 PyPDF2 库来处理 PDF 文件"

        elif file_extension == ".docx":
            # Word文档
            try:
                from docx import Document

                doc_file = io.BytesIO(file_content)
                doc = Document(doc_file)
                text = ""
                for paragraph in doc.paragraphs:
                    text += paragraph.text + "\n"
                return text
            except ImportError:
                return "错误: 需要安装 python-docx 库来处理 Word 文件"

        elif file_extension == ".pptx":
            # PowerPoint演示文稿
            try:
                from pptx import Presentation

                ppt_file = io.BytesIO(file_content)
                prs = Presentation(ppt_file)
                text = ""
                for slide in prs.slides:
                    for shape in slide.shapes:
                        if hasattr(shape, "text"):
                            text += shape.text + "\n"
                return text
            except ImportError:
                return "错误: 需要安装 python-pptx 库来处理 PowerPoint 文件"

        elif file_extension in [".xlsx", ".xls"]:
            # Excel电子表格
            try:
                import openpyxl

                excel_file = io.BytesIO(file_content)
                workbook = openpyxl.load_workbook(excel_file)
                text = ""
                for sheet in workbook.worksheets:
                    text += f"工作表: {sheet.title}\n"
                    for row in sheet.iter_rows(values_only=True):
                        row_text = "\t".join(
                            [str(cell) if cell is not None else "" for cell in row]
                        )
                        text += row_text + "\n"
                    text += "\n"
                return text
            except ImportError:
                return "错误: 需要安装 openpyxl 库来处理 Excel 文件"

        else:
            return f"不支持的文件类型: {file_extension}"

    except Exception as e:
        return f"提取文件内容时出错: {str(e)}"


def zongjie_file(fileurl: str) -> str:
    client = openai.OpenAI(
        api_key=key,
        base_url=url,
    )
    down_url = create_presigned_url(fileurl)
    logger.info(f"Generated presigned URL: {down_url}")
    # 从预签名URL下载文件内容
    try:
        response = requests.get(down_url, timeout=60)
        response.raise_for_status()

        # 从URL中获取文件扩展名
        file_extension = os.path.splitext(fileurl.split("?")[0])[1].lower()

        # 根据文件类型提取文本内容
        file_content = extract_text_from_file(response.content, file_extension)

        if (
            file_content is None
            or file_content.startswith("错误:")
            or file_content.startswith("不支持")
        ):
            return file_content or "无法提取文件内容"

        # 限制内容长度（避免超过API限制）
        max_length = 500000
        if len(file_content) > max_length:
            file_content = file_content[:max_length] + "\n...(内容过长，已截断)"

        # 构造提示词，让AI总结文件内容
        content = (
            f"请使用一句话总结以下文件的内容：返回markdown格式给我\n\n{file_content}"
        )

    except requests.exceptions.RequestException as e:
        return f"下载文件失败: {str(e)}"
    except Exception as e:
        return f"处理文件时出错: {str(e)}"

    chat = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": content}],
    )
    return chat.choices[0].message.content


def yulan_file(fileurl: str) -> str:
    client = openai.OpenAI(
        api_key=key,
        base_url=url,
    )
    down_url = create_presigned_url(fileurl)
    logger.info(f"Generated presigned URL: {down_url}")
    # 从预签名URL下载文件内容
    try:
        response = requests.get(down_url, timeout=60)
        response.raise_for_status()

        # 从URL中获取文件扩展名
        file_extension = os.path.splitext(fileurl.split("?")[0])[1].lower()

        # 根据文件类型提取文本内容
        file_content = extract_text_from_file(response.content, file_extension)

        if (
            file_content is None
            or file_content.startswith("错误:")
            or file_content.startswith("不支持")
        ):
            return file_content or "无法提取文件内容"

        # 限制内容长度（避免超过API限制）
        max_length = 500000
        if len(file_content) > max_length:
            file_content = file_content[:max_length] + "\n...(内容过长，已截断)"

        # 构造提示词，让AI总结文件内容
        content = (
            f"识别以下文件的内容：返回markdown格式给我，返回前500字\n\n{file_content}"
        )

    except requests.exceptions.RequestException as e:
        return f"下载文件失败: {str(e)}"
    except Exception as e:
        return f"处理文件时出错: {str(e)}"

    chat = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": content}],
    )
    return chat.choices[0].message.content


def pigai_two_file(two_file_urls: TwoFileUrls) -> dict:
    """对比两个文件，批改作业并给出分数和建议"""
    client = openai.OpenAI(
        api_key=key,
        base_url=url,
    )

    try:
        # 下载标准答案文件
        down_url1 = create_presigned_url(two_file_urls.url1)
        logger.info(f"Generated presigned URL for answer: {down_url1}")
        response1 = requests.get(down_url1, timeout=60)
        response1.raise_for_status()

        # 提取标准答案内容
        file_extension1 = os.path.splitext(two_file_urls.url1.split("?")[0])[1].lower()
        answer_content = extract_text_from_file(response1.content, file_extension1)

        if (
            answer_content is None
            or answer_content.startswith("错误:")
            or answer_content.startswith("不支持")
        ):
            return {
                "code": "20001",
                "message": f"无法提取标准答案内容: {answer_content}",
            }

        # 下载学生作业文件
        down_url2 = create_presigned_url(two_file_urls.url2)
        logger.info(f"Generated presigned URL for submission: {down_url2}")
        response2 = requests.get(down_url2, timeout=60)
        response2.raise_for_status()

        # 提取学生作业内容
        file_extension2 = os.path.splitext(two_file_urls.url2.split("?")[0])[1].lower()
        submission_content = extract_text_from_file(response2.content, file_extension2)

        if (
            submission_content is None
            or submission_content.startswith("错误:")
            or submission_content.startswith("不支持")
        ):
            return {
                "code": "20002",
                "message": f"无法提取学生作业内容: {submission_content}",
            }

        # 限制内容长度
        max_length = 200000
        if len(answer_content) > max_length:
            answer_content = answer_content[:max_length] + "\n...(内容过长，已截断)"
        if len(submission_content) > max_length:
            submission_content = (
                submission_content[:max_length] + "\n...(内容过长，已截断)"
            )

        # 构造批改提示词
        prompt = f"""你是一位专业的教师，请对比以下两份文件并进行批改评分。

**标准答案：**
{answer_content}

**学生提交的作业：**
{submission_content}

请按照以下格式返回评分结果（使用markdown格式）：

## 评分结果
**分数：** [0-100分]

## 优点
- [列出学生作业的优点]

## 不足之处
- [列出需要改进的地方]

## 详细反馈
[提供具体的批改意见和建议]

## 总评
[给出总体评价]
"""

        # 调用AI进行批改
        chat = client.chat.completions.create(
            model=model2,
            messages=[{"role": "user", "content": prompt}],
        )

        result = chat.choices[0].message.content

        # 尝试从结果中提取分数
        score = None
        import re

        score_match = re.search(r"\*\*分数：?\*\*\s*(\d+)", result)
        if score_match:
            score = int(score_match.group(1))

        return {
            "code": "20000",
            "message": "批改完成",
            "score": score,
            "feedback": result,
        }

    except requests.exceptions.RequestException as e:
        logger.error(f"下载文件失败: {str(e)}")
        return {"code": "20003", "message": f"下载文件失败: {str(e)}"}
    except Exception as e:
        logger.error(f"批改过程出错: {str(e)}")
        return {"code": "20004", "message": f"批改过程出错: {str(e)}"}


def generate_question(fileurl: str) -> dict:
    """根据文件内容生成相关问题，返回结构化的问题列表"""
    client = openai.OpenAI(
        api_key=key,
        base_url=url,
    )
    down_url = create_presigned_url(fileurl)
    logger.info(f"Generated presigned URL: {down_url}")
    # 从预签名URL下载文件内容
    try:
        response = requests.get(down_url, timeout=60)
        response.raise_for_status()

        # 从URL中获取文件扩展名
        file_extension = os.path.splitext(fileurl.split("?")[0])[1].lower()

        # 根据文件类型提取文本内容
        file_content = extract_text_from_file(response.content, file_extension)

        if (
            file_content is None
            or file_content.startswith("错误:")
            or file_content.startswith("不支持")
        ):
            return {"code": "20001", "message": file_content or "无法提取文件内容"}

        # 限制内容长度（避免超过API限制）
        max_length = 500000
        if len(file_content) > max_length:
            file_content = file_content[:max_length] + "\n...(内容过长，已截断)"

        # 构造提示词，让AI生成结构化的问题
        content = f"""请根据以下文件内容生成五个选择题。

文件内容：
{file_content}

请严格按照以下JSON格式返回，不要添加任何其他说明文字，只返回JSON数组：
[
  {{
    "question": "问题内容",
    "options": ["选项A", "选项B", "选项C", "选项D"],
    "correctAnswer": "0",
    "type": "single",
    "q_score": "10"
  }}
]

注意：
1. correctAnswer 是正确答案的索引（0-3），用字符串表示
2. type 固定为 "single" 表示单选题
3. q_score 是每题分数，用字符串表示
4. 只返回JSON数组，不要有其他内容
"""

    except requests.exceptions.RequestException as e:
        logger.error(f"下载文件失败: {str(e)}")
        return {"code": "20002", "message": f"下载文件失败: {str(e)}"}
    except Exception as e:
        logger.error(f"处理文件时出错: {str(e)}")
        return {"code": "20003", "message": f"处理文件时出错: {str(e)}"}

    try:
        chat = client.chat.completions.create(
            model=model2,
            messages=[{"role": "user", "content": content}],
        )

        result = chat.choices[0].message.content
        logger.info(f"AI返回的原始结果: {result}")

        # 尝试解析JSON
        import json
        import re

        # 提取JSON部分（去除可能的markdown代码块标记）
        json_match = re.search(r"```(?:json)?\s*(\[.*?\])\s*```", result, re.DOTALL)
        if json_match:
            json_str = json_match.group(1)
        else:
            # 如果没有代码块，尝试直接查找JSON数组
            json_match = re.search(r"\[.*?\]", result, re.DOTALL)
            if json_match:
                json_str = json_match.group(0)
            else:
                json_str = result

        # 解析JSON
        questions = json.loads(json_str)

        # 为每个问题添加uuid
        import uuid as uuid_lib

        for question in questions:
            question["uuid"] = str(uuid_lib.uuid4())
            # 确保所有字段都是字符串
            if "correctAnswer" in question:
                question["correctAnswer"] = str(question["correctAnswer"])
            if "q_score" in question:
                question["q_score"] = str(question["q_score"])
            if "type" not in question:
                question["type"] = "single"

        return {"code": "20000", "message": "问题生成成功", "questions": questions}

    except json.JSONDecodeError as e:
        logger.error(f"JSON解析失败: {str(e)}, 原始内容: {result}")
        return {"code": "20004", "message": f"AI返回的内容无法解析为JSON: {str(e)}"}
    except Exception as e:
        logger.error(f"生成问题时出错: {str(e)}")
        return {"code": "20005", "message": f"生成问题时出错: {str(e)}"}


def generate_signle_question(fileurl: str) -> dict:
    """根据文件内容生成一道选择题，返回结构化的问题"""
    client = openai.OpenAI(
        api_key=key,
        base_url=url,
    )
    down_url = create_presigned_url(fileurl)
    logger.info(f"Generated presigned URL: {down_url}")
    # 从预签名URL下载文件内容
    try:
        response = requests.get(down_url, timeout=60)
        response.raise_for_status()

        # 从URL中获取文件扩展名
        file_extension = os.path.splitext(fileurl.split("?")[0])[1].lower()

        # 根据文件类型提取文本内容
        file_content = extract_text_from_file(response.content, file_extension)

        if (
            file_content is None
            or file_content.startswith("错误:")
            or file_content.startswith("不支持")
        ):
            return {"code": "20001", "message": file_content or "无法提取文件内容"}

        # 限制内容长度（避免超过API限制）
        max_length = 500000
        if len(file_content) > max_length:
            file_content = file_content[:max_length] + "\n...(内容过长，已截断)"

        # 构造提示词，让AI生成一道题
        content = f"""请根据以下文件内容生成一道选择题。

文件内容：
{file_content}

请严格按照以下JSON格式返回，不要添加任何其他说明文字，只返回JSON对象：
{{
  "question": "问题内容",
  "options": ["选项A", "选项B", "选项C", "选项D"],
  "correctAnswer": "0",
  "type": "single",
  "q_score": "10"
}}

注意：
1. correctAnswer 是正确答案的索引（0-3），用字符串表示
2. type 固定为 "single" 表示单选题
3. q_score 是每题分数，用字符串表示
4. 只返回JSON对象，不要有其他内容
"""

    except requests.exceptions.RequestException as e:
        logger.error(f"下载文件失败: {str(e)}")
        return {"code": "20002", "message": f"下载文件失败: {str(e)}"}
    except Exception as e:
        logger.error(f"处理文件时出错: {str(e)}")
        return {"code": "20003", "message": f"处理文件时出错: {str(e)}"}

    try:
        chat = client.chat.completions.create(
            model=model2,
            messages=[{"role": "user", "content": content}],
        )

        result = chat.choices[0].message.content
        logger.info(f"AI返回的原始结果: {result}")

        # 尝试解析JSON
        import json
        import re

        # 提取JSON部分（去除可能的markdown代码块标记）
        json_match = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", result, re.DOTALL)
        if json_match:
            json_str = json_match.group(1)
        else:
            # 如果没有代码块，尝试直接查找JSON对象
            json_match = re.search(r"\{.*?\}", result, re.DOTALL)
            if json_match:
                json_str = json_match.group(0)
            else:
                json_str = result

        # 解析JSON
        question = json.loads(json_str)

        # 添加uuid
        import uuid as uuid_lib

        question["uuid"] = str(uuid_lib.uuid4())

        # 确保所有字段都是字符串
        if "correctAnswer" in question:
            question["correctAnswer"] = str(question["correctAnswer"])
        if "q_score" in question:
            question["q_score"] = str(question["q_score"])
        if "type" not in question:
            question["type"] = "single"

        return {"code": "20000", "message": "问题生成成功", "question": question}

    except json.JSONDecodeError as e:
        logger.error(f"JSON解析失败: {str(e)}, 原始内容: {result}")
        return {"code": "20004", "message": f"AI返回的内容无法解析为JSON: {str(e)}"}
    except Exception as e:
        logger.error(f"生成问题时出错: {str(e)}")
        return {"code": "20005", "message": f"生成问题时出错: {str(e)}"}


def generate_survey(survey_data: GenerateSurvey) -> dict:
    """根据文件内容生成指定数量的问卷题目"""

    client = openai.OpenAI(
        api_key=key,
        base_url=url,
    )

    # 验证 URL
    if not survey_data.url or not survey_data.url.strip():
        return {"code": "20001", "message": "文件URL不能为空"}

    down_url = create_presigned_url(survey_data.url)
    logger.info(f"Generated presigned URL: {down_url}")

    try:
        # 下载文件内容
        response = requests.get(down_url, timeout=60)
        response.raise_for_status()

        # 从URL中获取文件扩展名
        file_extension = os.path.splitext(survey_data.url.split("?")[0])[1].lower()

        # 根据文件类型提取文本内容
        file_content = extract_text_from_file(response.content, file_extension)

        if (
            file_content is None
            or file_content.startswith("错误:")
            or file_content.startswith("不支持")
        ):
            return {"code": "20002", "message": f"无法提取文件内容: {file_content}"}

        # 限制内容长度
        max_length = 500000
        if len(file_content) > max_length:
            file_content = file_content[:max_length] + "\n...(内容过长，已截断)"

        # 构造提示词
        prompt = f"""请根据以下文件内容生成 {survey_data.question_count} 道问卷调查。

文件内容：
{file_content}

请严格按照以下JSON格式返回，不要添加任何其他说明文字，只返回JSON数组：
[
  {{
    "q_question": "调查问卷内容",
    "q_options": ["选项1", "选项2", "选项3", "选项4", "选项5"]
  }}
]

注意：
1. q_question 是调查问卷内容，应该与文件内容相关
2. q_options 是选项数组，通常包含3-5个选项
3. 生成 {survey_data.question_count} 道问卷
4. 只返回JSON数组，不要有其他内容
"""

        # 调用AI生成问卷
        chat = client.chat.completions.create(
            model=model2,
            messages=[{"role": "user", "content": prompt}],
        )

        result = chat.choices[0].message.content
        logger.info(f"AI返回的原始结果: {result}")

        # 提取JSON部分
        json_match = re.search(r"```(?:json)?\s*(\[.*?\])\s*```", result, re.DOTALL)
        if json_match:
            json_str = json_match.group(1)
        else:
            json_match = re.search(r"\[.*?\]", result, re.DOTALL)
            if json_match:
                json_str = json_match.group(0)
            else:
                json_str = result

        # 解析JSON
        surveys = json.loads(json_str)

        return {"code": "20000", "message": "问卷生成成功", "suverys": surveys}

    except requests.exceptions.RequestException as e:
        logger.error(f"下载文件失败: {str(e)}")
        return {"code": "20003", "message": f"下载文件失败: {str(e)}"}
    except json.JSONDecodeError as e:
        logger.error(f"JSON解析失败: {str(e)}")
        return {"code": "20004", "message": f"AI返回的内容无法解析为JSON: {str(e)}"}
    except Exception as e:
        logger.error(f"生成问卷时出错: {str(e)}")
        return {"code": "20005", "message": f"生成问卷时出错: {str(e)}"}


def ai_generate_plan(
    course_name: str, course_description: str, start_date: str
) -> dict:
    """根据课程信息生成13周的教学计划"""
    client = openai.OpenAI(
        api_key=key,
        base_url=url,
    )

    # 构造提示词
    prompt = f"""请根据以下课程信息生成13周的教学计划。

课程名称：{course_name}
课程简介：{course_description}
开始时间：{start_date}

请为每周生成教学主题(title)和日期(date)。日期应该从开始时间开始，每周递增7天。

请严格按照以下JSON格式返回，不要添加任何其他说明文字，只返回JSON数组：
[
  {{
    "week": 1,
    "title": "第一周教学主题",
    "date": "2025-01-01",
    "materials": [],
    "assignments": [],
    "quizzes": [],
    "surveys": []
  }}
]

注意：
1. week 是周次编号，从1到13
2. title 是该周的教学主题，应该与课程内容相关，循序渐进
3. date 是该周的日期，格式为 YYYY-MM-DD，每周递增7天
4. materials、assignments、quizzes、surveys 都是空数组
5. 生成13周的完整教学计划
6. 只返回JSON数组，不要有其他内容
"""

    try:
        # 调用AI生成教学计划
        chat = client.chat.completions.create(
            model=model2,
            messages=[{"role": "user", "content": prompt}],
        )

        result = chat.choices[0].message.content
        logger.info(f"AI返回的原始结果: {result}")

        # 提取JSON部分
        json_match = re.search(r"```(?:json)?\s*(\[.*?\])\s*```", result, re.DOTALL)
        if json_match:
            json_str = json_match.group(1)
        else:
            json_match = re.search(r"\[.*?\]", result, re.DOTALL)
            if json_match:
                json_str = json_match.group(0)
            else:
                json_str = result

        # 解析JSON
        plan = json.loads(json_str)

        # 确保有13周的数据
        if len(plan) != 13:
            logger.warning(f"生成的计划只有 {len(plan)} 周，预期13周")

        return {"code": "20000", "message": "教学计划生成成功", "plan": plan}

    except json.JSONDecodeError as e:
        logger.error(f"JSON解析失败: {str(e)}")
        return {"code": "20001", "message": f"AI返回的内容无法解析为JSON: {str(e)}"}
    except Exception as e:
        logger.error(f"生成教学计划时出错: {str(e)}")
        return {"code": "20002", "message": f"生成教学计划时出错: {str(e)}"}


def ai_analysis(text: str) -> dict:
    """对问卷回答情况进行AI分析，返回结构化的分析结果"""
    client = openai.OpenAI(
        api_key=key,
        base_url=url,
    )

    # 构造提示词
    prompt = f"""你是一位专业的数据分析师，请对以下问卷调查的回答情况进行深入分析。

问卷回答数据：
{text}

请从以下几个维度进行分析，并以markdown格式返回：

## 整体概况
- 总结问卷的基本情况（回答人数、完成率等）

## 关键发现
- 列出3-5个最重要的发现或趋势

## 答案分布分析
- 分析各题目的答案分布特点
- 识别高频答案和异常数据

## 受访者意见总结
- 归纳共性问题和建议
- 提取有价值的个性化反馈

## 改进建议
- 基于数据提出具体的改进建议

## 结论
- 总体评价和重要提示

请确保分析客观、专业，数据支撑充分。
"""

    try:
        # 调用AI进行分析
        chat = client.chat.completions.create(
            model=model2,
            messages=[{"role": "user", "content": prompt}],
        )

        result = chat.choices[0].message.content
        logger.info(f"AI分析完成")

        return {"code": "20000", "message": "分析完成", "analysis": result}

    except Exception as e:
        logger.error(f"AI分析时出错: {str(e)}")
        return {"code": "20001", "message": f"分析时出错: {str(e)}"}


def ai_generate_note(data: GenerateNote) -> dict:
    """根据课程内容生成学习笔记 - 分三次调用AI分别生成标题、内容和标签"""
    client = openai.OpenAI(
        api_key=key,
        base_url=url,
    )

    down_url = create_presigned_url(data.url)
    logger.info(f"Generated presigned URL: {down_url}")

    try:
        # 下载文件内容
        response = requests.get(down_url, timeout=60)
        response.raise_for_status()

        # 从URL中获取文件扩展名
        file_extension = os.path.splitext(data.url.split("?")[0])[1].lower()

        # 根据文件类型提取文本内容
        file_content = extract_text_from_file(response.content, file_extension)

        if (
            file_content is None
            or file_content.startswith("错误:")
            or file_content.startswith("不支持")
        ):
            return {"code": "20001", "message": f"无法提取文件内容: {file_content}"}

        # 限制内容长度
        max_length = 500000
        if len(file_content) > max_length:
            file_content = file_content[:max_length] + "\n...(内容过长，已截断)"

        # 第一次调用：生成笔记内容
        logger.info("第一步：生成笔记内容")
        content_prompt = f"""Please generate detailed study notes based on the following course content and user requirements.

Course Material Content:
{file_content}

Note Generation Requirements:
{data.content}

Please generate complete note content in markdown format, not exceeding 500 words, including the following structure:

## Core Knowledge Points
- List main knowledge points and concepts

## Detailed Content
- Expand and explain important content
- Include necessary examples and explanations

## Key Difficulties
- Mark content that requires special attention

## Summary
- Briefly summarize this learning content

Ensure the content is detailed, well-structured, and highlights key points. Only return the note content in markdown format, without any other explanatory text.
"""

        content_chat = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": content_prompt}],
        )
        content = content_chat.choices[0].message.content.strip()
        logger.info(f"内容生成完成，长度: {len(content)}")

        # 第二次调用：基于生成的内容生成标题
        logger.info("第二步：基于生成的笔记内容生成标题")
        title_prompt = f"""Please extract a concise title based on the following generated study note content.

Note Content:
{content}

User Requirements:
{data.content}

Please only return a concise and clear title, no more than 20 words, that accurately summarizes the core theme of the notes. Do not include any other explanatory text.
"""

        title_chat = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": title_prompt}],
        )
        title = title_chat.choices[0].message.content.strip()
        logger.info(f"标题生成完成: {title}")

        # 第三次调用：基于生成的内容生成标签
        logger.info("第三步：基于生成的笔记内容生成标签")
        tags_prompt = f"""Please generate 3-5 relevant tags based on the following generated study note content for classification and retrieval.

Note Title: {title}

Note Content:
{content}

User Requirements:
{data.content}

Please strictly return the tag array in the following JSON format, without any other explanatory text:
["tag1", "tag2", "tag3", "tag4", "tag5"]

Requirements:
1. Tags should be concise, 2-6 words each
2. Tags should accurately reflect the theme and content of the notes
3. Generate 3-5 tags
4. Only return the JSON array, no other content
"""

        tags_chat = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": tags_prompt}],
        )
        tags_result = tags_chat.choices[0].message.content.strip()
        logger.info(f"标签生成完成: {tags_result}")

        # 解析标签JSON
        try:
            # 提取JSON数组
            json_match = re.search(
                r"```(?:json)?\s*(\[.*?\])\s*```", tags_result, re.DOTALL
            )
            if json_match:
                json_str = json_match.group(1)
            else:
                json_match = re.search(r"\[.*?\]", tags_result, re.DOTALL)
                if json_match:
                    json_str = json_match.group(0)
                else:
                    json_str = tags_result

            tags = json.loads(json_str)
            if not isinstance(tags, list):
                tags = []
        except json.JSONDecodeError as e:
            logger.error(f"标签JSON解析失败: {str(e)}, 原始内容: {tags_result}")
            tags = []

        return {
            "code": "20000",
            "message": "笔记生成成功",
            "title": title,
            "content": content,
            "tags": tags,
        }

    except requests.exceptions.RequestException as e:
        logger.error(f"下载文件失败: {str(e)}")
        return {"code": "20002", "message": f"下载文件失败: {str(e)}"}
    except Exception as e:
        logger.error(f"生成笔记时出错: {str(e)}")
        return {"code": "20003", "message": f"生成笔记时出错: {str(e)}"}


def ai_generate_assignment(data: GenerateAssignment) -> dict:
    """根据课程内容生成作业题目 - 分三次调用AI分别生成内容、标题和答案"""
    client = openai.OpenAI(
        api_key=key,
        base_url=url,
    )

    down_url = create_presigned_url(data.url_file_name)
    logger.info(f"Generated presigned URL: {down_url}")

    try:
        # 下载文件内容
        response = requests.get(down_url, timeout=60)
        response.raise_for_status()

        # 从URL中获取文件扩展名
        file_extension = os.path.splitext(data.url_file_name.split("?")[0])[1].lower()

        # 根据文件类型提取文本内容
        file_content = extract_text_from_file(response.content, file_extension)

        if (
            file_content is None
            or file_content.startswith("错误:")
            or file_content.startswith("不支持")
        ):
            return {"code": "20001", "message": f"无法提取文件内容: {file_content}"}

        # 限制内容长度
        max_length = 5000
        if len(file_content) > max_length:
            file_content = file_content[:max_length] + "\n...(内容过长，已截断)"

        # 第一次调用：根据文件生成作业内容
        logger.info("第一步：根据文件内容生成作业内容")
        content_prompt = f"""Please generate detailed assignment content based on the following course content.

Course Material Content:
{file_content}

User Requirements:
{data.content}

Please generate complete assignment content that includes:
1. Assignment background and objectives
2. Specific assignment requirements and tasks
3. Submission format and important notes

Requirements:
- Assignment content should be detailed, specific, and actionable
- Moderate difficulty level, aligned with course requirements
- Use markdown format
- Content should not exceed 800 words

Only return the assignment content, without any other explanatory text.
"""

        content_chat = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": content_prompt}],
        )
        assignment_content = content_chat.choices[0].message.content.strip()
        logger.info(f"作业内容生成完成，长度: {len(assignment_content)}")

        # 第二次调用：基于生成的作业内容生成标题
        logger.info("第二步：基于作业内容生成标题")
        title_prompt = f"""Please extract a concise assignment title based on the following generated assignment content.

Assignment Content:
{assignment_content}

User Requirements:
{data.content}

Please only return a concise and clear title, no more than 30 words, that accurately summarizes the core task of the assignment. Do not include any other explanatory text.
"""

        title_chat = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": title_prompt}],
        )
        assignment_title = title_chat.choices[0].message.content.strip()
        logger.info(f"作业标题生成完成: {assignment_title}")

        # 第三次调用：基于生成的作业内容生成参考答案
        logger.info("第三步：基于作业内容生成参考答案")
        answer_prompt = f"""Please generate detailed reference answers or grading criteria based on the following assignment content.

Assignment Title: {assignment_title}

Assignment Content:
{assignment_content}

User Requirements:
{data.content}

Please generate:
1. Complete reference answers (if it's Q&A questions)
2. Or grading criteria and key points (if it's open-ended assignment)
3. Key knowledge points and problem-solving approaches

Requirements:
- Answers should be detailed, accurate, and instructive
- Use markdown format
- Highlight key points and difficulties
- Content should not exceed 1000 words

Only return the reference answer content, without any other explanatory text.
"""

        answer_chat = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": answer_prompt}],
        )
        assignment_answer = answer_chat.choices[0].message.content.strip()
        logger.info(f"参考答案生成完成，长度: {len(assignment_answer)}")

        return {
            "code": "20000",
            "message": "作业生成成功",
            "title": assignment_title,
            "content": assignment_content,
            "answer": assignment_answer,
        }

    except requests.exceptions.RequestException as e:
        logger.error(f"下载文件失败: {str(e)}")
        return {"code": "20002", "message": f"下载文件失败: {str(e)}"}
    except Exception as e:
        logger.error(f"生成作业时出错: {str(e)}")
        return {"code": "20003", "message": f"生成作业时出错: {str(e)}"}


def ai_pigai(assign_title: str,assign_content: str,assign_answer: str,student_answer_file_name_url: str) -> dict:
    """根据作业内容和学生答案文件进行AI批改"""
    client = openai.OpenAI(
        api_key=key,
        base_url=url,
    )
    
    # 组合作业问题和参考答案
    question = assign_title + "\n\n" + assign_content + "\n\nReference Answer:\n" + assign_answer
    
    try:
        # 下载学生提交的文件
        down_url = create_presigned_url(student_answer_file_name_url)
        logger.info(f"Generated presigned URL for student submission: {down_url}")
        response = requests.get(down_url, timeout=60)
        response.raise_for_status()
        
        # 从URL中获取文件扩展名
        file_extension = os.path.splitext(student_answer_file_name_url.split("?")[0])[1].lower()
        
        # 根据文件类型提取文本内容
        student_answer = extract_text_from_file(response.content, file_extension)
        
        if (
            student_answer is None
            or student_answer.startswith("错误:")
            or student_answer.startswith("不支持")
        ):
            return {"code": "20001", "message": f"Unable to extract student answer content: {student_answer}"}
        
        # 限制内容长度
        max_length = 200000
        if len(question) > max_length:
            question = question[:max_length] + "\n...(Content truncated)"
        if len(student_answer) > max_length:
            student_answer = student_answer[:max_length] + "\n...(Content truncated)"
        
        # 构造英文批改提示词
        prompt = f"""You are a professional teacher. Please grade the student's assignment submission based on the assignment requirements and reference answer.

**Assignment Requirements and Reference Answer:**
{question}

**Student's Submission:**
{student_answer}

Please return the grading result in the following markdown format:
Requirements: No more than 200 words.!!!!!!!!!!!
## Grading Result
**Score:** [0-100]

## Strengths
- [List the strengths of the student's work]

## Areas for Improvement
- [List areas that need improvement]

## Detailed Feedback
[Provide specific grading comments and suggestions]

## Overall Evaluation
[Provide an overall assessment]
"""
        
        # 调用AI进行批改
        chat = client.chat.completions.create(
            model=model2,
            messages=[{"role": "user", "content": prompt}],
        )
        
        feedback = chat.choices[0].message.content
        logger.info(f"AI grading completed")
        
        # 尝试从结果中提取分数
        score = None
        score_match = re.search(r"\*\*Score:?\*\*\s*(\d+)", feedback)
        if score_match:
            score = int(score_match.group(1))
        
        return {
            "code": "20000",
            "message": "Grading completed",
            "score": score,
            "feedback": feedback,
        }
    
    except requests.exceptions.RequestException as e:
        logger.error(f"Failed to download file: {str(e)}")
        return {"code": "20002", "message": f"Failed to download file: {str(e)}"}
    except Exception as e:
        logger.error(f"Error during grading: {str(e)}")
        return {"code": "20003", "message": f"Error during grading: {str(e)}"}
