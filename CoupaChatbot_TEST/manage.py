# -*- coding: utf-8 -*-
'''
项目管理和辅助工具
'''
#2023/03/03 QTAF自动生成

import sys
import os


PROJ_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJ_ROOT not in sys.path:
    sys.path.insert(0, PROJ_ROOT)
EXLIB_DIR = os.path.join(PROJ_ROOT, 'exlib')
if os.path.isdir(EXLIB_DIR):
    for filename in os.listdir(EXLIB_DIR):
        if filename.endswith('.egg'):
            lib_path = os.path.join(EXLIB_DIR, filename)
            if os.path.isfile(lib_path) and lib_path not in sys.path:
                sys.path.insert(0, lib_path)

from testbase.management import ManagementTools

if __name__ == '__main__':
    import warnings
    warnings.filterwarnings("ignore", message=" line buffering (buffering=1) isn't supported in binary mode, the default buffer size will be used")
    warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made to host 'tw-bsm-test-114d.web.app'")

    ManagementTools().run()
