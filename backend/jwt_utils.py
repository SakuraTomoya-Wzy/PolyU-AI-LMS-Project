import jwt
import os
from dotenv import load_dotenv
from datetime import datetime, timedelta, timezone
from typing import Dict, Any, Optional, Union, Tuple

load_dotenv()

# 配置常量
# DEFAULT_SECRET_KEY = "your-secret-key-here"  # 生产环境应从环境变量读取
DEFAULT_SECRET_KEY = os.getenv("DEFAULT_SECRET_KEY")
DEFAULT_ALGORITHM = "HS256"
DEFAULT_EXPIRES_IN = timedelta(hours=2400)


def generate_token(
    payload: Dict[str, Any], 
    secret_key: str = DEFAULT_SECRET_KEY,   
    expires_in: timedelta = DEFAULT_EXPIRES_IN,
    algorithm: str = DEFAULT_ALGORITHM
) -> str:
    """
    生成 JWT token
    
    Args:
        payload: 要编码的数据
        secret_key: 密钥
        expires_in: 过期时间间隔
        algorithm: 加密算法
        
    Returns:
        生成的 JWT token 字符串
    """
    now = datetime.now(timezone.utc)
    
    # 创建完整的 payload
    token_payload = {
        **payload,
        "iat": now,
        "exp": now + expires_in,
        "nbf": now
    }
    
    return jwt.encode(token_payload, secret_key, algorithm=algorithm)

def verify_token(
    token: str,
    secret_key: str = DEFAULT_SECRET_KEY,
    algorithms: list = None
) -> Tuple[bool, Union[Dict[str, Any], str]]:
    """
    验证并解码 JWT token
    
    Args:
        token: JWT token 字符串
        secret_key: 密钥
        algorithms: 允许的算法列表
        
    Returns:
        (成功标志, 解码后的payload或错误信息)
    """
    if algorithms is None:
        algorithms = [DEFAULT_ALGORITHM]
    
    try:
        decoded = jwt.decode(token, secret_key, algorithms=algorithms)
        return True, decoded
    except jwt.ExpiredSignatureError:
        return False, "Token 已过期"
    except jwt.InvalidTokenError as e:
        return False, f"无效的 Token: {str(e)}"

