# coding:utf-8
"""
@file: getInfoFromUser.py
@desc:for COA case by get info from user
"""
from web_api_test_cases.api_test_base import WebBaseTestCase
from testbase import datadrive
from testbase.testcase import TestCase


thread_id = [WebBaseTestCase.get_thread_id() for i in range(6)]



@datadrive.DataDrive({
    #only one result return
    'oneResult_data':{
        'payload': [
            {
                "message": " how to choose the Contracting Legal Entity？",
                'requisition_id': 24648,
                "thread_id": thread_id[0]
            },
            {
                "message": "Netherlands",
                'requisition_id': 24648,
                "thread_id": thread_id[0]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[0],
                "message": "A Contracting Legal Entity is the specific legally registered company or organization that is officially entering into a purchasing contract (entity name will show on invoice, PO or Contract). "
                           "After selecting the Contracting Legal Entity in your requisition, this legal entity will have the obligation to pay the invoice."
                           "\nPlease tell me which country will pay for your purchase."
            },
            {
                "thread_id": thread_id[0],
                "message": "##contain##in##**TWNET - Thoughtworks Netherlands B.V.**##"
            }
        ]
    },
    #more than one result return
    'twoResult_data': {
        'payload': [
            {
                "message": "how to choose the Contracting Legal Entity？",
                'requisition_id': 24648,
                "thread_id": thread_id[1]
            },
            {
                "message": "Finland",
                'requisition_id': 24648,
                "thread_id": thread_id[1]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[1],
                "message": "A Contracting Legal Entity is the specific legally registered company or organization that is officially entering into a purchasing contract (entity name will show on invoice, PO or Contract). "
                           "After selecting the Contracting Legal Entity in your requisition, this legal entity will have the obligation to pay the invoice."
                           "\nPlease tell me which country will pay for your purchase."
            },
            {
                "thread_id": thread_id[1],
                "message": "##contain##in##**FINOY - Fourkind Global Oy**;**TWFIN - Thoughtworks Finland Oy**##"
            }
        ]
    },
    #no permission result return
    'noPermission_data': {
        'payload': [
            {
                "message": "how to choose the Contracting Legal Entity？",
                'requisition_id': 24648,
                "thread_id": thread_id[2]
            },
            {
                "message": "China",
                'requisition_id': 24648,
                "thread_id": thread_id[2]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[2],
                "message": "A Contracting Legal Entity is the specific legally registered company or organization that is officially entering into a purchasing contract (entity name will show on invoice, PO or Contract). "
                           "After selecting the Contracting Legal Entity in your requisition, this legal entity will have the obligation to pay the invoice."
                           "\nPlease tell me which country will pay for your purchase."
            },
            {
                "thread_id": thread_id[2],
                "message": "##contain##in##permission;choose;**China**;contact;support@thoughtworks.com##"
            }
        ]
    },
    #country no mapping result return
    'noMapping_data': {
        'payload': [
            {
                "message": "how to choose the Contracting Legal Entity？",
                'requisition_id': 24648,
                "thread_id": thread_id[3]
            },
            {
                "message": "France",
                'requisition_id': 24648,
                "thread_id": thread_id[3]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[3],
                "message": "A Contracting Legal Entity is the specific legally registered company or organization that is officially entering into a purchasing contract (entity name will show on invoice, PO or Contract). "
                           "After selecting the Contracting Legal Entity in your requisition, this legal entity will have the obligation to pay the invoice."
                           "\nPlease tell me which country will pay for your purchase."
            },
            {
                "thread_id": thread_id[3],
                "message": "Now we don\'t have any contracting legal entity in **France**. Please confirm which country will pay for your requisition."
            }
        ]
    },
    #simple chat in a word
    'simpleChat_data': {
        'payload': [
            {
                "message": "how to choose the Contracting Legal Entity for Switzerland？",
                'requisition_id': 24648,
                "thread_id": thread_id[4]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[4],
                "message": "##contain##in##**TWSWI - Thoughtworks Schweiz GmbH**##"
            }
        ]
    },
    #switch segment from COA to Dept
    'switchSegment_data': {
        'payload': [
            {
                "message": "how to choose the Contracting Legal Entity?",
                'requisition_id': 24648,
                "thread_id": thread_id[5]
            },
            {
                "message": "Switzerland",
                'requisition_id': 24648,
                "thread_id": thread_id[5]
            },
            {
                "message": "help me search for the department and location",
                'requisition_id': 24648,
                "thread_id": thread_id[5]
            },
            {
                "message": "i am purchasing for GITS",
                'requisition_id': 24648,
                "thread_id": thread_id[5]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[5],
                "message": "A Contracting Legal Entity is the specific legally registered company or organization that is officially entering into a purchasing contract (entity name will show on invoice, PO or Contract). "
                           "After selecting the Contracting Legal Entity in your requisition, this legal entity will have the obligation to pay the invoice."
                           "\nPlease tell me which country will pay for your purchase."
            },
            {
                "thread_id": thread_id[5],
                "message": "##contain##in##**TWSWI - Thoughtworks Schweiz GmbH**##"
            },
            {
                "thread_id": thread_id[5],
                "message": "##contain##in##whom;employee name;ID;Primary Organization Home;POH;department;bear##"
            },
            {
                "thread_id": thread_id[5],
                "message": "##contain##in##**Global IT Services (5V)**;**Global Corporate (0000-TWRKS)**##"
            }
        ]
    }
})
class TestChatbotCOAFromUser(WebBaseTestCase):
    """
    scenario:user account_security_type =2
    """
    status = WebBaseTestCase.EnumStatus.Ready
    action = "chat_agent"
    tags = "main"










if __name__ == '__main__':
    from testbase.testcase import debug_run_all

    debug_run_all()