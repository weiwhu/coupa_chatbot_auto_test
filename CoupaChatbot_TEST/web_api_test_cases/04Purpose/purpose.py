# coding:utf-8
"""
@file: purpose.py
@desc:get purpose by screenshot scenario
"""
from web_api_test_cases.api_test_base import WebBaseTestCase
from testbase import datadrive
from testbase.testcase import TestCase


thread_id = [WebBaseTestCase.get_thread_id() for i in range(5)]






@datadrive.DataDrive({
    'success_data': {
        'payload': [
            {
                "message": "Please help me choose the Purpose.",
                'requisition_id': 6558,
                "thread_id": thread_id[0]
            },
            {
                "message": "here you are",
                'requisition_id': 6558,
                "thread_id": thread_id[0],
                "snapshot": "UK-COA.png"
            }
        ],
        'result': [
            {
                "thread_id": thread_id[0],
                "message": "Have you finish selecting other segments? If so, please provide a screenshot of your selection in other segments. If not, I suggest you choose other segments first."
            },
            {
                "thread_id": thread_id[0],
                "message": "According to the other segments you have chosen, you can only choose the purpose: **Internal < $5,000 per unit (852000)**."
            }
        ]
    },
    'coaNoPermission_data': {
        'payload': [
            {
                "message": "Please help me choose the Purpose.",
                'requisition_id': 6558,
                "thread_id": thread_id[1]
            },
            {
                "message": "here you are",
                'requisition_id': 6558,
                "thread_id": thread_id[1],
                "snapshot": "CAD-COA.png"
            }
        ],
        'result': [
            {
                "thread_id": thread_id[1],
                "message": "Have you finish selecting other segments? If so, please provide a screenshot of your selection in other segments. If not, I suggest you choose other segments first."
            },
            {
                "thread_id": thread_id[1],
                "message": "No access to the Contracting Legal Entity you have chosen. Please check the permission and provide a screenshot again."
            }
        ]
    },
    'uncompleted_data': {
        'payload': [
            {
                "message": "Please help me choose the Purpose.",
                'requisition_id': 6558,
                "thread_id": thread_id[2]
            },
            {
                "message": "here you are",
                'requisition_id': 6558,
                "thread_id": thread_id[2],
                "snapshot": "uncompleted.png"
            }
        ],
        'result': [
            {
                "thread_id": thread_id[2],
                "message": "Have you finish selecting other segments? If so, please provide a screenshot of your selection in other segments. If not, I suggest you choose other segments first."
            },
            {
                "thread_id": thread_id[2],
                "message": "The segments are unclear or incomplete. Please provide a screenshot again and confirm the information is clear and complete."
            }
        ]
    },
})
class TestChatbotGetScreenshot(WebBaseTestCase):
    """
    scenario:get purpose by screenshot
    """
    status = WebBaseTestCase.EnumStatus.Ready
    action = "chat_agent"
    tags = "main"

    def run_test(self):
        ret_exps = self.casedata.get("result", None)
        data_payloads = self.casedata.get("payload", None)

        for data_payload in data_payloads:
            if data_payload.get('snapshot',None):
                file_path = self.test_resources.get_file(data_payload['snapshot'])
                data_payload['file'] = {'snapshot': ('snapshot', open(file_path, 'rb'), 'image/png')}
                data_payload.pop('snapshot')
            else:
                data_payload['file'] = None


        for ids, ret_exp in enumerate(ret_exps):
            ret_req = self.request_action(data_payload=data_payloads[ids],file=data_payloads[ids]['file'])

            if ret_exp:
                diff_values = self.response_check_json(
                    exp_resp=ret_exp,
                    act_resp=ret_req.json()
                )
                self.assert_("result check: {}".format(diff_values), not diff_values)
            else:
                self.assert_("NOT FIND expect result!", False)




@datadrive.DataDrive({
    'success_data': {
        'payload': [
            {
                "message": "Please help me choose the Contracting Legal Entity.",
                'requisition_id': 6558,
                "thread_id": thread_id[3]
            },
            {
                "message": "UK",
                'requisition_id': 6558,
                "thread_id": thread_id[3]
            },
            {
                "message": "Please help me choose the Purpose.",
                'requisition_id': 6558,
                "thread_id": thread_id[3]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[3],
                "message": "A Contracting Legal Entity is the specific legally registered company or organization that is officially entering into a purchasing contract (entity name will show on invoice, PO or Contract). "
                           "After selecting the Contracting Legal Entity in your requisition, this legal entity will have the obligation to pay the invoice.\n"
                           "Please tell me which country will pay for your purchase."
            },
            {
                "thread_id": thread_id[3],
                "message": "Contracting Legal Entity in **UK** as follows:\n**TWUKD - Thoughtworks Limited**"
            },
            {
                "thread_id": thread_id[3],
                "message": "According to your permission of Contracting Legal Entity, the commodity you have chosen, you can choose the purpose as follows: \n"
                           "1. **Client Project: Billable (470010)** means the client project will be the cost center, and the client will pay extra, and you must choose the client project in the project segment.\n"
                           "2. **Client Project: Non-billable (470015)** means the client project will be the cost center, and the client will not pay extra, and you must choose the client project in the project segment.\n"
                           "3. **Internal (852000)** means the Thoughtworks code will be the cost center, it\'s our Thoughtworks internal expenses.\n"
                           "4. **Internal - Professional Services (474000)** means the Thoughtworks code will be the cost center, it\'s our Thoughtworks internal expenses.\n"
            }
        ]
    }
})
class TestChatbotGetCOAInfo(WebBaseTestCase):
    """
    scenario:get purpose by COA information
    """
    status = WebBaseTestCase.EnumStatus.Ready
    action = "chat_agent"
    tags = "main"





if __name__ == '__main__':
    from testbase.testcase import debug_run_all

    debug_run_all()