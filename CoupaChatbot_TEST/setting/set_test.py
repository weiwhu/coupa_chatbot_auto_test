# -*- coding: utf-8 -*-
"""
测试环境配置文件
"""

import os
from dotenv import load_dotenv

load_dotenv()

def get_project_root(path):
    """
    # 使用 setting.set_ 配置文件， 会改变 "project root"
    """
    temp_root = os.path.dirname(path)
    if not os.path.exists(os.path.join(temp_root, "manage.py")):
        temp_root = get_project_root(temp_root)
    return temp_root


PROJECT_ROOT = get_project_root(os.path.abspath(__file__))

#assert_断言失败用例会继续执行
QTAF_ASSERT_CONTINUE = False


COUPA_USER_CONTEXT = {'user_id': 2968, 'locale': 'en-AU'}
HTTP_SCHEMA = "https"
HOST = "tw-bsm-test-114d.web.app"

PUBLIC_KEY = os.environ.get("PUBLIC_KEY")
SECRET_KEY = os.environ.get("SECRET_KEY")
ISSUER = os.environ.get("ISSUER")

SENDER_EMAIL = os.environ.get("SENDER_EMAIL")
EMAIL_PASSWORD = os.environ.get("EMAIL_PASSWORD")
