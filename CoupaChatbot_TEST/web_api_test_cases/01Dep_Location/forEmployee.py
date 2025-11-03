# coding:utf-8
"""
@file: forEmployee.py
@desc:for employee name or id case
"""
from web_api_test_cases.api_test_base import WebBaseTestCase
from testbase import datadrive
from testbase.testcase import TestCase


sameName_thread_id = WebBaseTestCase.get_thread_id()
more5Location_thread_id = WebBaseTestCase.get_thread_id()




@datadrive.DataDrive({
    # 问候语
    'greet_data': {
        'payload': [{
            'requisition_id': 24837,
            "message": "hi"
        }],
        'result': [{
            "thread_id": "##exist##",
            "message": "##contain##in##hello;location;department;Contracting Legal Entitie##"
        }]
    },
    # 为自己购买
    'forMe_data': {
        'payload': [
            {
                'requisition_id': 24837,
                "message": "i am purchase for myself,how to choose the department and location?"
            }
        ],
        'result': [{
            "thread_id": "##exist##",
            "message": "##contain##in##**DEC Region (1S)**;**London (0501-UKSTH)**##"
        }]
    },
    # 为自己购买，预期不返回是否coupa用户
    'forMe_notExp_data': {
        'payload': [{
            'requisition_id': 24837,
            "message": "i buy for myself,how to choose the department and location"
        }],
        'result': [{
            "thread_id": "##exist##",
            "message": "##contain##not in##active;coupa;approver##"
        }],
    },
    # 验证chatbot是否有询问为谁购买
    'forWhom_data': {
        'payload': [{
            'requisition_id': 24837,
            "message": "how to choose the department and location?"
        }],
        'result': [{
            "thread_id": "##exist##",
            "message": "##contain##in##employee name;ID;Primary Organization Home;(POH);department;bear##"
        }],
    },
    # 非coupa用户
    'notActive_data': {
        'payload': [{
            'requisition_id': 24837,
            "message": "how to choose the department and location for employee 45310?"
        }],
        'result': [{
            "thread_id": "##exist##",
            "message": "##contain##in##**Chhavi Sharma;45310;**Global IT Services (5V)**;"
                       "**Global Corporate (0000-TWRKS)**;not;user;Coupa;coupa-support@thoughtworks.com##"
        }]
    },
    # 查询regional员工
    'regional_data': {
        'payload': [{
            'requisition_id': 24837,
            "message": "how to choose the department and location for employee 27158?"
        }],
        'result': [{
            "thread_id": "##exist##",
            "message": "##contain##in##**Chris Schwarz;**Finance (80)**;**Global Corporate (0000-TWRKS)**;"
                       "purchasing;region;country;city;bear;active;coupa;approver##"
        }],
    },
    # 无关对话
    'random_data': {
        'payload': [{
            'requisition_id': 24837,
            "message": "what's the weather like today?"
        }],
        'result': [{
            "thread_id": "##exist##",
            "message": "Sorry, I can only help you with filling in the billing code. Please ask me about that."
        }],

    },
    # BU存在，返回1个相同BU的Location-BU
    'LocationBU_notExist_1data': {
        'payload': [{
            'requisition_id': 24837,
            "message": "how to choose the department and location for employee 44933?"
        }],
        'result': [{
            "thread_id": "##exist##",
            "message": "##contain##in##**Alicia Jackson;44933;**Business Services (72)**;"
                       "**Global Corporate (0000-TWRKS)**;not;user;Coupa;coupa-support@thoughtworks.com##"
        }]
    },
    # BU存在，返回4个相同BU的Location-BU
    'LocationBU_notExist_4data': {
        'payload': [{
            'requisition_id': 24837,
            "message": "how to choose the department and location for employee 13650?"
        }],
        'result': [{
            "thread_id": "##exist##",
            "message": "##contain##in##**Gabriel Gavasso;13650;**OPS - Tech & BusServ, Healthcare & Life Science, Media & Publishing (2N)**;"
                       "**Madrid (1802-TWESP)**;**Barcelona (1801-TWESP)**;**Málaga (1803-TWESP)**;**Spain Corporate (1800-TWESP)**;"
                       "confirm;active;user;Coupa;approver##"
        }]
    },
    # BU不存在
    'BU_notExist_data': {
        'payload': [{
            'requisition_id': 24837,
            "message": "how to choose the department and location for employee Priya Malhotra?"
        }],
        'result': [{
            "thread_id": "##exist##",
            "message": "##contain##in##**Priya Malhotra;**DEC Region (1S)**;"
                       "location and business unit;not;user;Coupa;coupa-support@thoughtworks.com##"
        }]
    },
    # department不存在
    'department_notExist_data': {
        'payload': [{
            'requisition_id': 24837,
            "message": "how to choose the department and location for employee 43835?"
        }],
        'result': [{
            "thread_id": "##exist##",
            "message": "##contain##in##Chris Kron;Global Corporate;(0000-TWRKS);coupa-support@thoughtworks.com##"
        }],
        # 暂时没有这样的数据
        '__attrs__': {"status": TestCase.EnumStatus.Suspend}
    },
    # department不存在,预期不返回department信息
    'department_notExist_notExp_data': {
        'payload': [{
            'requisition_id': 24837,
            "message": "how to choose the department and location for 43835?"
        }],
        'result': [{
            "thread_id": "##exist##",
            "message": "##contain##not in##IT - Tools;(5P)##"
        }],
        # 暂时没有这样的数据
        '__attrs__': {"status": TestCase.EnumStatus.Suspend}
    },
    # 查询不存在的员工
    'employee_notExist_data': {
        'payload': [{
            'requisition_id': 24837,
            "message": "how to choose the department and location for employee wakanda?"
        }],
        'result': [{
            "thread_id": "##exist##",
            "message": "##contain##in##sorry;find;active;employee;check;ID;Jigsaw##"
        }]
    },
})
class TestChatbotForEmp(WebBaseTestCase):
    """
    scenario:single request for employee information
    """
    status = WebBaseTestCase.EnumStatus.Ready
    action = "chat_agent"
    tags = "main"












@datadrive.DataDrive({
    'sameName_data':{
        'payload': [
            {
                "message": "how to choose the department and location for Qian Zhang?",
                'requisition_id': 24837,
                "thread_id": sameName_thread_id
            },
            {
                "message": "46947",
                'requisition_id': 24837,
                "thread_id": sameName_thread_id
            }
        ],
        'result': [
            {
                "thread_id": sameName_thread_id,
                "message": "##contain##in##Qian Zhang;employee##"
            },
            {
                "thread_id": sameName_thread_id,
                "message": "##contain##in##**Global IT Services (5V)**;**Global Corporate (0000-TWRKS)**;not;user;Coupa;coupa-support@thoughtworks.com##"
            }
        ]
    }
})
class TestChatbotSameName(WebBaseTestCase):
    """
    sequence scenario:same name employee
    """
    status = WebBaseTestCase.EnumStatus.Ready
    action = "chat_agent"
    tags = "main"







@datadrive.DataDrive({
    'normal_data':{
        'payload': [
            {
                "message": "how to choose the department and location for 39406?",
                'requisition_id': 24837,
                "thread_id": more5Location_thread_id
            },
            {
                "message": "Berlin",
                'requisition_id': 24837,
                "thread_id": more5Location_thread_id
            }
        ],
        'result': [
            {
                "thread_id": more5Location_thread_id,
                "message": "##contain##in##5;cost locations;which;city;bear##"
            },
            {
                "thread_id": more5Location_thread_id,
                "message": "##contain##in##**OPS - Auto & Manufacturing (2E)**;**Berlin (1103-TWDEU)**;"
                           "not;user;Coupa;coupa-support@thoughtworks.com##"
            }
        ]
    }
})
class TestChatbotMore5Location(WebBaseTestCase):
    """
    sequence scenario:found more than 5 cost locations that match，which city will bear the cost
    """
    status = WebBaseTestCase.EnumStatus.Ready
    action = "chat_agent"
    tags = "main"



















if __name__ == '__main__':
    from testbase.testcase import debug_run_all

    debug_run_all()
