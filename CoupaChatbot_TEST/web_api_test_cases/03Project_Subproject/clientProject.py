# coding:utf-8
"""
@file: clientProject.py
@desc:get client project code scenario
"""
from web_api_test_cases.api_test_base import WebBaseTestCase
from testbase import datadrive
from testbase.testcase import TestCase


thread_id = [WebBaseTestCase.get_thread_id() for i in range(5)]






@datadrive.DataDrive({
    'oneResult_data': {
        'payload': [
            {
                "message": "Please help me choose the project?",
                'requisition_id': 24648,
                "thread_id": thread_id[0]
            },
            {
                "message": "this is for an client project,and i purchasing for Shaun Jayaraj",
                'requisition_id': 24648,
                "thread_id": thread_id[0]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[0],
                "message": "Could you let me know if this is for an internal or client project? Otherwise, if you know any other information, you can tell me too, such as a subproject name, or if you are purchasing for someone else."
            },
            {
                "thread_id": thread_id[0],
                "message": "According to **Shaun Jayaraj**'s (Employee ID **10871**) recent assignments, the project may be: \n"
                           "**The Crown Estate** - **TCE - AI PoC Pipeline**"
            }
        ]
    },
    'twoResult_data': {
        'payload': [
            {
                "message": "Please help me choose the project?",
                'requisition_id': 24648,
                "thread_id": thread_id[1]
            },
            {
                "message": "this is for an client project,and i purchasing for Vignessh Vaidyanathan",
                'requisition_id': 24648,
                "thread_id": thread_id[1]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[1],
                "message": "Could you let me know if this is for an internal or client project? Otherwise, if you know any other information, you can tell me too, such as a subproject name, or if you are purchasing for someone else."
            },
            {
                "thread_id": thread_id[1],
                "message": "According to **Vignessh Vaidyanathan**'s (Employee ID **11198**) recent assignments, the projects may be as follows:\n"
                           "1. **Smarsh** - **Smarsh Infosec and Infra requirement**\n"
                           "2. **Smarsh** - **Smarsh Infosec vulnerability Fixes and SDK Creation**\n"
            }
        ]
    },
    'accountSelect_data': {
        'payload': [
            {
                "message": "Please help me choose the project?",
                'requisition_id': 24648,
                "thread_id": thread_id[2]
            },
            {
                "message": "this is for an client project,and i purchasing for Kalaiarasi Srinivasaramanan",
                'requisition_id': 24648,
                "thread_id": thread_id[2]
            },
            {
                "message": "GoFundMe",
                'requisition_id': 24648,
                "thread_id": thread_id[2]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[2],
                "message": "Could you let me know if this is for an internal or client project? Otherwise, if you know any other information, you can tell me too, such as a subproject name, or if you are purchasing for someone else."
            },
            {
                "thread_id": thread_id[2],
                "message": "According to **Kalaiarasi Srinivasaramanan**'s (Employee ID **13021**) assignments, we got more than 5 projects and more than 1 accounts. "
                           "The accounts are as follows. Please tell me which account you want to choose:\n"
                           "1. **Apple**\n2. **GoFundMe**\n"
            },
            {
                "thread_id": thread_id[2],
                "message": "According to **Kalaiarasi Srinivasaramanan**'s (Employee ID **13021**) recent assignments, the project may be: \n"
                           "**GoFundMe** - **Crypto Payment Integration**"
            }
        ]
    },
})
class TestChatbotGetAssignment(WebBaseTestCase):
    """
    scenario:get client project code from assignment by employee id
    """
    status = WebBaseTestCase.EnumStatus.Ready
    action = "chat_agent"
    tags = "main"












@datadrive.DataDrive({
    # department: 1S ,location: 0501
    'allUser_data': {
        'payload': [
            {
                "message": "Please help me choose the project?",
                'requisition_id': 99,
                "thread_id": thread_id[3]
            },
            {
                "message": "this is for an client project,and i purchasing for 45569",
                'requisition_id': 99,
                "thread_id": thread_id[3]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[3],
                "message": "Could you let me know if this is for an internal or client project? Otherwise, if you know any other information, you can tell me too, such as a subproject name, or if you are purchasing for someone else."
            },
            {
                "thread_id": thread_id[3],
                "message": "According to the information given and Coupa users' historical requisitions, we found this project name matches your need:\n"
                           "Project: **RX Global** - **Client Development**\nSub-project: **Client Development**"
            }
        ]
    },
    'noFound_data': {
        'payload': [
            {
                "message": "Please help me choose the project?",
                'requisition_id': 24648,
                "thread_id": thread_id[4]
            },
            {
                "message": "this is for an client project,and i purchasing for 45569",
                'requisition_id': 24648,
                "thread_id": thread_id[4]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[4],
                "message": "Could you let me know if this is for an internal or client project? Otherwise, if you know any other information, you can tell me too, such as a subproject name, or if you are purchasing for someone else."
            },
            {
                "thread_id": thread_id[4],
                "message": "Based on the information provided, we were unable to find a matching project code in our system. "
                           "Please communicate with your stakeholder to get the right project information."
            }
        ]
    },
})
class TestChatbotGetRequisition(WebBaseTestCase):
    """
    scenario:get client project code from requisition
    """
    status = WebBaseTestCase.EnumStatus.Ready
    action = "chat_agent"
    tags = "main"








if __name__ == '__main__':
    from testbase.testcase import debug_run_all

    debug_run_all()