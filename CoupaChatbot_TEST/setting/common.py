# coding:utf-8
"""
@file: common.py
@desc: setting common file
"""

import os


def get_project_root(path):
    """
    # 使用 setting.set_143 配置文件， 会改变 "project root: /sec-bj/test/BVT/setting"
    """
    temp_root = os.path.dirname(path)
    if not os.path.exists(os.path.join(temp_root, "manage.py")):
        temp_root = get_project_root(temp_root)
    return temp_root
