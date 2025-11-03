# coding:utf-8
"""
@file: updateRegionRes.py
@desc:update poh or employee regional department response case
"""
from web_api_test_cases.api_test_base import WebBaseTestCase
from testbase import datadrive
from testbase.testcase import TestCase

thread_id = [WebBaseTestCase.get_thread_id() for i in range(6)]




@datadrive.DataDrive({
    # regional dept,expect update response
    'regional_dept_data': {
        'payload': [
            {
                'thread_id': thread_id[0],
                'requisition_id': 24837,
                "message": "how to choose the department and location? i am purchasing for Change Management."
            }
        ],
        'result': [
            {
                "thread_id": thread_id[0],
                "message": "##contain##in##Change Management;any;country;city;bear;**Global Corporate (0000-TWRKS)**;which##"
            }
        ],
    },
    # global dept expect not return
    'global_dept_data': {
        'payload': [
            {
                'thread_id': thread_id[1],
                'requisition_id': 24837,
                "message": "how to choose the department and location? i am purchasing for GITS."
            }
        ],
        'result': [
            {
                "thread_id": thread_id[1],
                "message": "##contain##not in##any;country;city;bear;which##"
            }
        ],
    }
})
class TestChatbotUpResForPOH(WebBaseTestCase):
    """
    scenario：update response for poh scenario when the dept is regional,
              same as:If you are purchasing for global, select Global Corporate 0000-TWRKS as the cost location.
    """
    status = WebBaseTestCase.EnumStatus.Ready
    action = "chat_agent"
    tags = "main"







@datadrive.DataDrive({
    # regional dept and location not 0000-TWRKS,expect update response
    'regional_dept_data': {
        'payload': [
            {
                'thread_id': thread_id[2],
                'requisition_id': 24837,
                "message": "how to choose the department and location? i am purchasing for Amanda Rada."
            }
        ],
        'result': [
            {
                "thread_id": thread_id[2],
                "message": "##contain##in##**Finance (80)**;**Toronto (2401-TWCAD)**;region;country;city;bear;"
                           "**Global Corporate (0000-TWRKS)**;NOT;user;coupa-support@thoughtworks.com##"
            }
        ],
    },
    # regional dept and location is 0000-TWRKS,expect not update response
    'regional_dept_TWRKS_data': {
        'payload': [
            {
                'thread_id': thread_id[3],
                'requisition_id': 24837,
                "message": "how to choose the department and location? i am purchasing for Love Paliwal."
            }
        ],
        'result': [
            {
                "thread_id": thread_id[3],
                "message": "##contain##not in##purchasing for global##"
            }
        ],
    },
    # global dept expect not return
    'global_dept_data': {
        'payload': [
            {
                'thread_id': thread_id[4],
                'requisition_id': 24837,
                "message": "how to choose the department and location? i am purchasing for Phillip Yogore."
            }
        ],
        'result': [
            {
                "thread_id": thread_id[4],
                "message": "##contain##not in##purchasing for global##"
            }
        ],
    },
    #no global and no regional dept expect not return
    'no_global_regional_dept_data': {
        'payload': [
            {
                'thread_id': thread_id[5],
                'requisition_id': 24837,
                "message": "how to choose the department and location? i am purchasing for Richard Lau."
            }
        ],
        'result': [
            {
                "thread_id": thread_id[5],
                "message": "##contain##not in##country;city;bear;Global Corporate (0000-TWRKS);which##"
            }
        ],
    },
})
class TestChatbotUpResForEmployee(WebBaseTestCase):
    """
    scenario：update response for Employee scenario when the dept is regional,
              same as:If you are purchasing for global, select Global Corporate 0000-TWRKS as the cost location.
    """
    status = WebBaseTestCase.EnumStatus.Ready
    action = "chat_agent"
    tags = "main"







if __name__ == '__main__':
    from testbase.testcase import debug_run_all

    debug_run_all()