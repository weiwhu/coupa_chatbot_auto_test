# coding:utf-8
"""
@file: getInfoByRequisition.py
@desc:for COA case by get info from requisition
"""
from web_api_test_cases.api_test_base import WebBaseTestCase
from testbase import datadrive
from testbase.testcase import TestCase


thread_id = [WebBaseTestCase.get_thread_id() for i in range(6)]



@datadrive.DataDrive({
    # from requisition line get the COA info and user have permission to choose
    'success_getLine_data': {
        'payload': [
            {
                "message": "Please help me search for the right Contracting Legal Entity.",
                'requisition_id': 33991,
                "thread_id": thread_id[0]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[0],
                "message": "##contain##in##Based on your data input on the requisition;**TWUKD - Thoughtworks Limited**##"
            }
        ]
    },
    # from requisition header get the COA info and user have permission to choose
    'success_getHeader_data': {
        'payload': [
            {
                "message": "Please help me search for the right Contracting Legal Entity.",
                'requisition_id': 33990,
                "thread_id": thread_id[1]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[1],
                "message": "##contain##in##Based on your data input on the requisition;**TWUKD - Thoughtworks Limited**##"
            }
        ]
    },
    #from requisition line get the COA info and user have no permission to choose
    'noPermission_data':{
        'payload': [
            {
                "message": "Please help me search for the right Contracting Legal Entity.",
                'requisition_id': 33989,
                "thread_id": thread_id[2]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[2],
                "message": "Based on your data input on the requisition, "
                           "this is the TW Contract Legal Entity you need: **TWUSA - Thoughtworks, Inc.**, "
                           "but you don't have permission to use this Contract Legal Entity. "
                           "Please email coupa-support@thoughtworks.com to add an additional accounts group to your profile. "
                           "Make sure you cc your manager for access change approval."
            }
        ]
    },
    # more than one requisition line,will ask user to choose which line need help;
    # requisition header attachments have US invoice;line 1 have no attachment, Line 2 have UK attachments
    'twoRequisitionLine_data': {
        'payload': [
            {
                "message": "Please help me search for the right Contracting Legal Entity.",
                'requisition_id': 32179,
                "thread_id": thread_id[3]
            },
            {
                "message": "line 2",
                'requisition_id': 32179,
                "thread_id": thread_id[3]
            },
            {
                "message": "line 1",
                'requisition_id': 32179,
                "thread_id": thread_id[3]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[3],
                "message": "Hello! Can you tell me which requisition line (basket item line) needs my help to choose the correct billing code for your purchase?\n\n"
                                "Line **1**: **Magic Keyboard with Numeric Keypad**\n"
                                "Line **2**: **USB optical mouse - Mac/PC**"
            },
            {
                "thread_id": thread_id[3],
                "message": "Based on your data input on the requisition, this is the TW Contract Legal Entity you should use: **TWUKD - Thoughtworks Limited**\n"
                            "One requisition can only use one Contracting Legal Entity."
            },
            {
                "thread_id": thread_id[3],
                "message": "Based on your data input on the requisition, this is the TW Contract Legal Entity you need: **TWUSA - Thoughtworks, Inc.**, "
                           "but you don't have permission to use this Contract Legal Entity. "
                           "Please email coupa-support@thoughtworks.com to add an additional accounts group to your profile. "
                           "Make sure you cc your manager for access change approval.\n"
                           "One requisition can only use one Contracting Legal Entity."
            }
        ]
    },
})
class TestChatbotCOAByRequisition(WebBaseTestCase):
    """
    scenario:user account_security_type =2,get COA information in requisition,,run in test env
    """
    status = WebBaseTestCase.EnumStatus.Ready
    action = "chat_agent"
    tags = "test"








@datadrive.DataDrive({
    # from requisition line get the COA info and user have permission to choose
    'success_getRequisition_data': {
        'payload': [
            {
                "message": "Please help me search for the right Contracting Legal Entity.",
                'requisition_id': 641,
                "thread_id": thread_id[0]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[0],
                "message": "##contain##in##Based on your data input on the requisition;**TWUKD - Thoughtworks Limited**##"
            }
        ]
    },
    #from requisition line get the COA info and user have no permission to choose
    'noPermission_data':{
        'payload': [
            {
                "message": "Please help me search for the right Contracting Legal Entity.",
                'requisition_id': 2650,
                "thread_id": thread_id[2]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[2],
                "message": "Based on your data input on the requisition, "
                           "this is the TW Contract Legal Entity you need: **TWUSA - Thoughtworks, Inc.**, "
                           "but you don't have permission to use this Contract Legal Entity. "
                           "Please email coupa-support@thoughtworks.com to add an additional accounts group to your profile. "
                           "Make sure you cc your manager for access change approval."
            }
        ]
    },
    # more than one requisition line,will ask user to choose which line need help;
    # requisition header attachments have US invoice;line 1 have no attachment, Line 2 have UK attachments
    'twoRequisitionLine_data': {
        'payload': [
            {
                "message": "Please help me search for the right Contracting Legal Entity.",
                'requisition_id': 33992,
                "thread_id": thread_id[3]
            },
            {
                "message": "line 2",
                'requisition_id': 33992,
                "thread_id": thread_id[3]
            },
            {
                "message": "line 1",
                'requisition_id': 33992,
                "thread_id": thread_id[3]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[3],
                "message": "Hello! Can you tell me which requisition line (basket item line) needs my help to choose the correct billing code for your purchase?\n\n"
                                "Line **1**: **Magic Keyboard with Numeric Keypad**\n"
                                "Line **2**: **USB optical mouse - Mac/PC**"
            },
            {
                "thread_id": thread_id[3],
                "message": "Based on your data input on the requisition, this is the TW Contract Legal Entity you should use: **TWUKD - Thoughtworks Limited**\n"
                            "One requisition can only use one Contracting Legal Entity."
            },
            {
                "thread_id": thread_id[3],
                "message": "Based on your data input on the requisition, this is the TW Contract Legal Entity you need: **TWUSA - Thoughtworks, Inc.**, "
                           "but you don't have permission to use this Contract Legal Entity. "
                           "Please email coupa-support@thoughtworks.com to add an additional accounts group to your profile. "
                           "Make sure you cc your manager for access change approval.\n"
                           "One requisition can only use one Contracting Legal Entity."
            }
        ]
    },
})
class TestChatbotCOAByRequisition(WebBaseTestCase):
    """
    scenario:user account_security_type =2,get COA information in requisition,run in prod env
    """
    status = WebBaseTestCase.EnumStatus.Ready
    action = "chat_agent"
    tags = "prod"






if __name__ == '__main__':
    from testbase.testcase import debug_run_all

    debug_run_all()