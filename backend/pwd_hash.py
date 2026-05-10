import hashlib
import secrets
import base64

def hash_password_with_salt(password):
    """使用盐值的密码哈希"""
    # 生成随机盐值（16字节）
    salt = secrets.token_bytes(16)
    # 将密码和盐值结合
    password_bytes = password.encode('utf-8')
    salted_password = salt + password_bytes
    # 创建哈希
    hash_object = hashlib.sha256(salted_password)
    hash_bytes = hash_object.digest()
    # 将盐值和哈希值结合存储
    combined = salt + hash_bytes
    # 返回base64编码的结果
    return base64.b64encode(combined).decode('utf-8')

def verify_password(password, stored_hash):
    """验证密码是否正确"""
    # 解码存储的哈希
    combined = base64.b64decode(stored_hash.encode('utf-8'))
    # 提取盐值（前16字节）
    salt = combined[:16]
    # 提取存储的哈希值（后32字节）
    stored_hash_bytes = combined[16:]
    
    # 使用相同的盐值哈希输入的密码
    password_bytes = password.encode('utf-8')
    salted_password = salt + password_bytes
    hash_object = hashlib.sha256(salted_password)
    computed_hash = hash_object.digest()
    
    # 比较哈希值
    return computed_hash == stored_hash_bytes