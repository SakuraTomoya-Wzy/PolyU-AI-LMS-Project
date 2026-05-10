# 1-后端运行说明
1. 把命令行切到backend文件夹下，即后端，例如cd backend
2. 激活虚拟环境 source venv/bin/activate （windows是另一个命令，请自行google）
3. 运行 python main.py

# 2-命名规范
下划线命名法（snake_case）中，**文件名和函数名都使用小写字母**，单词之间用下划线分隔。

## 2.1 具体规则：

**文件名：**
- 全部小写：`user_profile.py`、`data_processor.js`、`config_manager.rb`
- 多个单词用下划线连接：`database_connection.py`
- 避免使用大写字母

**函数名：**
- 全部小写：`get_user_name()`、`calculate_total()`
- 单词间用下划线分隔：`validate_email_address()`、`process_payment_request()`

**类的命名**
即使在主要使用下划线命名法的编程语言中（如Python），类名通常会使用大驼峰命名法（PascalCase），这是一个广泛接受的惯例。

# 3-包管理
## 3.1 如何安装包？
第一步：切换到虚拟环境，上文已说过      
第二步：运行 pip install -r requirements.txt
## 3.2 代码引入了新包怎么办？
切换到虚拟环境，上文已说过      
运行 pip freeze > requirements.txt

# 4-代码结构
## 每一类功能需要在三层文件夹下单独起py文件，避免混乱
main文件是主入口，使用uvicorn服务器运行一个fastapi，这个文件里只写主要配置和引入controller层意境写好的router        
controller文件夹下写restful接口，只接数据不做逻辑       
service文件夹下写业务逻辑，不操作数据库     
dao文件夹下操作数据库

