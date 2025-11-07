# coding:utf-8
"""
@file: errorhelp.py
@desc:get error by screenshot and return descriptions to user scenario
"""
from web_api_test_cases.api_test_base import WebBaseTestCase
from testbase import datadrive
from testbase.testcase import TestCase


thread_id = [WebBaseTestCase.get_thread_id() for i in range(5)]






@datadrive.DataDrive({
    'success_data': {
        'payload': [
            {
                "message": "Please help me correct error messages.",
                'requisition_id': 6558,
                "thread_id": thread_id[0]
            },
            {
                "message": "",
                'requisition_id': 6558,
                "thread_id": thread_id[0],
                "snapshot": "errorhelp/errorHelp_screenshot.png"
            }
        ],
        'result': [
            {
                "thread_id": thread_id[0],
                "message": "Please provide a screenshot of your selection on the billing code."
            },
            {
                "thread_id": thread_id[0],
                "message": "You should fix the errors as follows:\n\n "
                           "1: Please use a China Location in Segment 6 or select a different Purpose\n "
                           "2: The department you selected only has combinations with Thoughtworks internal projects, therefore please select a project that begins with 'TW' or choose another department."
            }
        ]
    },
    'notErrorMsg_data': {
        'payload': [
            {
                "message": "Please help me correct error messages.",
                'requisition_id': 6558,
                "thread_id": thread_id[0]
            },
            {
                "message": "",
                'requisition_id': 6558,
                "thread_id": thread_id[0],
                "snapshot": "errorhelp/notError_screenshot.png"
            }
        ],
        'result': [
            {
                "thread_id": thread_id[0],
                "message": "Please provide a screenshot of your selection on the billing code."
            },
            {
                "thread_id": thread_id[0],
                "message": "Please provide a screenshot with error messages"
            }
        ]
    },
})
class TestChatbotErrorHelp(WebBaseTestCase):
    """
    scenario:get error msg by screenshot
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






if __name__ == '__main__':
    from testbase.testcase import debug_run_all

    debug_run_all()