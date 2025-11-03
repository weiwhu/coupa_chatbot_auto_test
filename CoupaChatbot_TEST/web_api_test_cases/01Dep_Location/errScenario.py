# coding:utf-8
"""
@file: errScenario.py
@desc:error request case
"""
from web_api_test_cases.api_test_base import WebBaseTestCase
from testbase import datadrive



@datadrive.DataDrive({
    # 输入none
    'None_data': {
        'payload': [{
            'requisition_id': 24837,
            "message": "None"
        }],
        'result': [{
            "error": "Invalid Input",
            "message": "Sorry, I couldn't process your request, please provide a valid text message."
        }]
    },
    # 输入set数据
    'Set_data': {
        'payload': [{
            'requisition_id': 24837,
            "message": "{12345,}"
        }],
        'result': [{
            "message": "Sorry, I can only help you with filling in the billing code. Please ask me about that."
            # "message": "Sorry, try 'help'."
        }]
    },
    # 输入list数据
    'List_data': {
        'payload': [{
            'requisition_id': 24837,
            "message": "[12345]"
        }],
        'result': [{
            "error": "Invalid Input",
            "message": "Sorry, I couldn't process your request, please provide a valid text message."
        }]
    },
    # 空输入
    'Empty_data': {
        'payload': [{
            'requisition_id': 24837,
            "message": ""
        }],
        'result': [{
            "message": "You didn't provide anything"
        }]
    },
})
class TestChatbotError(WebBaseTestCase):
    """
    异常请求验证
    """
    status = WebBaseTestCase.EnumStatus.Ready
    action = "chat_agent"
    tags = "main"



if __name__ == '__main__':
    from testbase.testcase import debug_run_all

    debug_run_all()