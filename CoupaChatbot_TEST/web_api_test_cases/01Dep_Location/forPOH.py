# coding:utf-8
"""
@file: forPOH.py
@desc:for POH or department case
"""
from web_api_test_cases.api_test_base import WebBaseTestCase
from testbase import datadrive
from testbase.testcase import TestCase

thread_id = [WebBaseTestCase.get_thread_id() for i in range(15)]



@datadrive.DataDrive({
    # 只搜到一个dept，找到1个location-bu
    'OneDept_OneLoca_data': {
        'payload': [{
            'requisition_id': 24837,
            "message": "how to choose the department and location? i am purchasing for DEC Canada."
        }],
        'result': [{
            "thread_id": "##exist##",
            "message": "##contain##in##**DEC Region (1S)**;**Toronto (2401-TWCAD)**##"
        }]
    },
    # 只搜到一个dept，找到5个以上location-bu,回复一个存在的地名
    'OneDept_more5Loca_data': {
        'payload': [
            {
                'thread_id': thread_id[0],
                'requisition_id': 24837,
                "message": "how to choose the department and location? i am purchasing for DEC IME - BFSI Practise."
            },
            {
                'thread_id': thread_id[0],
                'requisition_id': 24837,
                "message": "Pune"
            }
        ],
        'result': [
            {
                "thread_id": thread_id[0],
                "message": "##contain##in##**DEC BFSI (1U)**;which;country;city##"
            },
            {
                "thread_id": thread_id[0],
                "message": "##contain##in##**DEC BFSI (1U)**;**Pune (0402-TWIND)**;**Pune - 27AABCT3936G2ZA (0416-TWIND)**##"
            }
        ]
    },
    # 只搜到一个dept，找到5个以上location-bu,回复一个不存在的地名
    'OneDept_more5Loca_error_data': {
        'payload': [
            {
                'thread_id': thread_id[1],
                'requisition_id': 24837,
                "message": "how to choose the department and location? i am purchasing for DEC IME - BFSI Practise."
            },
            {
                'thread_id': thread_id[1],
                'requisition_id': 24837,
                "message": "Wuhan"
            }
        ],
        'result': [
            {
                "thread_id": thread_id[1],
                "message": "##contain##in##multiple;**DEC BFSI (1U)**;which;country;city##"
            },
            {
                "thread_id": thread_id[1],
                "message": "##contain##in##sorry;cannot;**DEC BFSI (1U)**;**DEC IME - BFSI Practise;different;reconfirm##"
            }
        ]
    },
    # 搜到多个dept，选择一个dept，找到5个以上location-bu
    'moreDept_more5Loca_data': {
        'payload': [
            {
                'thread_id': thread_id[2],
                'requisition_id': 24837,
                "message": "how to choose the department and location? i am purchasing for dec eu"
            },
            {
                'thread_id': thread_id[2],
                'requisition_id': 24837,
                "message": "Professional Services (PS)"
            },
            {
                'thread_id': thread_id[2],
                'requisition_id': 24837,
                "message": "Helsinki"
            }
        ],
        'result': [
            {
                "thread_id": thread_id[2],
                "message": "##contain##in##multiple;departments;**DEC Europe**##"
            },
            {
                "thread_id": thread_id[2],
                "message": "##contain##in##multiple;cost locations;**DEC Region (1S)**;which;country;city##"
            },
            {
                "thread_id": thread_id[2],
                "message": "##contain##in##**DEC Region (1S)**;**Helsinki (2202-TWFIN)**##"
            }
        ]
    },
    # 搜到多个dept，回复一个不存在的dept
    'moreDept_error_data': {
        'payload': [
            {
                'thread_id': thread_id[3],
                'requisition_id': 24837,
                "message": "how to choose the department and location? i am purchasing for DEC Europe"
            },
            {
                'thread_id': thread_id[3],
                'requisition_id': 24837,
                "message": "BHIBESDF"
            }
        ],
        'result': [
            {
                "thread_id": thread_id[3],
                "message": "##contain##in##multiple;departments;**DEC Europe**;Professional Services (PS);Operations (OPS)##"
            },
            {
                "thread_id": thread_id[3],
                "message": "##contain##in##purchasing;professional services;operations;(PS);(OPS)##"
            }
        ],
        # #结果不稳定，先屏蔽
        '__attrs__': {"status": TestCase.EnumStatus.Suspend}
    },
})
class TestChatbotFindOnePOH(WebBaseTestCase):
    """
    scenario：inputting data which just one POH can be match
    """
    status = WebBaseTestCase.EnumStatus.Ready
    action = "chat_agent"
    tags = "main"









@datadrive.DataDrive({
    # 搜到2-5个POH，选择一个POH，找到1个dept,找到5个以上location-bu，选择一个city，确定最终结果
    '2POH_1Dept_more5Loca_data': {
        'payload': [
            {
                'thread_id': thread_id[4],
                'requisition_id': 24837,
                "message": "how to choose the department and location? i am purchasing for Ecosystem Management"
            },
            {
                'thread_id': thread_id[4],
                'requisition_id': 24837,
                "message": "APAC"
            },
            {
                'thread_id': thread_id[4],
                'requisition_id': 24837,
                "message": "China"
            }
        ],
        'result': [
            {
                "thread_id": thread_id[4],
                "message": "##contain##in##POHs;APAC Ecosystem Management;Americas Ecosystem Management"
                           ";EMEI Ecosystem Management;Global Ecosystem Management##"
            },
            {
                "thread_id": thread_id[4],
                "message": "##contain##in##**OPS - Ecosystem Management (23)**;which;country;city##"
            },
            {
                "thread_id": thread_id[4],
                "message": "##contain##in##**OPS - Ecosystem Management (23)**;**China Corporate (0600-TWCHN)**##"
            }
        ]
    },
    # 搜到2-5个POH，选择一个POH，找到多个dept，选择一个dept,找到5个以上location-bu，选择一个city，确定最终结果
    '2POH_moreDept_more5Loca_data': {
        'payload': [
            {
                'thread_id': thread_id[5],
                'requisition_id': 24837,
                "message": "how to choose the department and location? i am purchasing for Digital Engineering Center India/Middle East"
            },
            {
                'thread_id': thread_id[5],
                'requisition_id': 24837,
                "message": "DEC IME"
            },
            {
                'thread_id': thread_id[5],
                'requisition_id': 24837,
                "message": "DEC Region (1S)"
            },
            {
                'thread_id': thread_id[5],
                'requisition_id': 24837,
                "message": "Pune"
            }
        ],
        'result': [
            {
                "thread_id": thread_id[5],
                "message": "##contain##in##POHs;**DEC IME**;**DEC IME - BFSI Practise**;"
                           "**DEC IME - Retail Practice**;**DEC India/Middle East**##"
            },
            {
                "thread_id": thread_id[5],
                "message": "##contain##in##departments;**DEC IME**;**DEC BFSI (1U)**;"
                           "**DEC Region (1S)**;**DEC Retail (1T)**##"
            },
            {
                "thread_id": thread_id[5],
                "message": "##contain##in##multiple;cost locations;**DEC Region (1S)**;which;country;city##"
            },
            {
                "thread_id": thread_id[5],
                "message": "##contain##in##cost locations;**DEC Region (1S)**;**Pune (0402-TWIND)**;**Pune - 27AABCT3936G2ZA (0416-TWIND)**##"
            }
        ]
    },
    # 搜到5个以上POH，询问region,找到1个dept,找到1个location-bu
    'more5POH_oneDept_oneLoca_data': {
        'payload': [
            {
                'thread_id': thread_id[6],
                'requisition_id': 24837,
                "message": "how to choose the department and location? i am purchasing for DEC."
            },
            {
                'thread_id': thread_id[6],
                'requisition_id': 24837,
                "message": "Canada"
            }
        ],
        'result': [
            {
                "thread_id": thread_id[6],
                "message": "##contain##in##5;POHs;match;which;region;bear##"
            },
            {
                "thread_id": thread_id[6],
                "message": "##contain##in##**DEC Region (1S)**;**Toronto (2401-TWCAD)**##"
            }
        ]
    },
    # 搜到5个以上POH，询问region，找到多个POH，选择一个POH，找到多个dept，选择一个dept,找到5个以上location-bu，选择一个city，确定最终结果
    'more5POH_oneDept_more5Loca_data': {
        'payload': [
            {
                'thread_id': thread_id[7],
                'requisition_id': 24837,
                "message": "how to choose the department and location? i am purchasing for DEC."
            },
            {
                'thread_id': thread_id[7],
                'requisition_id': 24837,
                "message": "IME"
            },
            {
                'thread_id': thread_id[7],
                'requisition_id': 24837,
                "message": "DEC IME"
            },
            {
                'thread_id': thread_id[7],
                'requisition_id': 24837,
                "message": "DEC BFSI (1U)"
            },
            {
                'thread_id': thread_id[7],
                'requisition_id': 24837,
                "message": "Noida"
            }
        ],
        'result': [
            {
                "thread_id": thread_id[7],
                "message": "##contain##in##5;POHs;match;which;region;bear##"
            },
            {
                "thread_id": thread_id[7],
                "message": "##contain##in##POHs;**DEC IME**;**DEC IME - BFSI Practise**;"
                           "**DEC IME - Retail Practice**;**DEC India/Middle East**##"
            },
            {
                "thread_id": thread_id[7],
                "message": "##contain##in##multiple;departments;**DEC IME**;**DEC BFSI (1U)**;**DEC Region (1S)**;**DEC Retail (1T)**##"
            },
            {
                "thread_id": thread_id[7],
                "message": "##contain##in##multiple;cost locations;**DEC BFSI (1U)**;which;country;city##"
            },
            {
                "thread_id": thread_id[7],
                "message": "##contain##in##**DEC BFSI (1U)**;**Noida (0410-TWIND)**##"
            }
        ]
    },
})
class TestChatbotFindMorePOH(WebBaseTestCase):
    """
    scenario：inputting data which more than two POHs can be match
    """
    status = WebBaseTestCase.EnumStatus.Ready
    action = "chat_agent"
    tags = "main"










@datadrive.DataDrive({
    # global dept found
    'global_dept_data': {
        'payload': [
            {
                'thread_id': thread_id[8],
                'requisition_id': 24837,
                "message": "how to choose the department and location? i am purchasing for GITS"
            }
        ],
        'result': [
            {
                "thread_id": thread_id[8],
                "message": "##contain##in##**Global IT Services (5V)**;**Global Corporate (0000-TWRKS)**##"
            }
        ],
    },
    # regional dept found
    'regional_dept_data': {
        'payload': [
            {
                'thread_id': thread_id[9],
                'requisition_id': 24837,
                "message": "how to choose the department and location? i am purchasing for Mkt Demand."
            },
            {
                'thread_id': thread_id[9],
                'requisition_id': 24837,
                "message": "wuhan"
            }
        ],
        'result': [
            {
                "thread_id": thread_id[9],
                "message": "##contain##in##**Mkt Demand (30)**;any;country;city;bear;which;will##"
            },
            {
                "thread_id": thread_id[9],
                "message": "##contain##in##**Mkt Demand (30)**;cost location;**Wuhan (0605-CNWHU)**##"
            }
        ],
    },
    # 2-5 dept found
    '2dept_data': {
        'payload': [
            {
                'thread_id': thread_id[10],
                'requisition_id': 24837,
                "message": "how to choose the department and location? i am purchasing for Finance."
            },
            {
                'thread_id': thread_id[10],
                'requisition_id': 24837,
                "message": "Finance (80)"
            },
            {
                'thread_id': thread_id[10],
                'requisition_id': 24837,
                "message": "beijing"
            }
        ],
        'result': [
            {
                "thread_id": thread_id[10],
                "message": "##contain##in##which;**Finance (80)**;**IT - GPSW Finance (8A)**##"
            },
            {
                "thread_id": thread_id[10],
                "message": "##contain##in##**Finance (80)**;any;country;city;which;bear##"
            },
            {
                "thread_id": thread_id[10],
                "message": "##contain##in##**Finance (80)**;cost location;**Beijing (0602-CNBSU)**##"
            }
        ],
    },
    # more than 5 dept found
    'more5Dept_data': {
        'payload': [
            {
                'thread_id': thread_id[11],
                'requisition_id': 24837,
                "message": "how to choose the department and location? i am purchasing for IT - GPSW"
            }
        ],
        'result': [
            {
                "thread_id": thread_id[11],
                "message": "##contain##in##5;departments;match;can;information;narrow down##"
            }
        ],
    },
    # none dept found
    'zeroDept_data': {
        'payload': [
            {
                'thread_id': thread_id[12],
                'requisition_id': 24837,
                "message": "how to choose the department and location? i am purchasing for POH GItadFg."
            }
        ],
        'result': [
            {
                "thread_id": thread_id[12],
                "message": "##contain##in##sorry;cannot;find;department;POH##"
            }
        ],
    },
})
class TestChatbotFindDept(WebBaseTestCase):
    """
    scenario：inputting data which match zero POH,then match dept
    """
    status = WebBaseTestCase.EnumStatus.Ready
    action = "chat_agent"
    tags = "main"









@datadrive.DataDrive({
    # 同时提供poh和employee信息，预期走poh匹配
    'poh_employee_data': {
        'payload': [
            {
                'thread_id': thread_id[13],
                'requisition_id': 24837,
                "message": "how to choose the department and location? i am purchasing for DEC and employee id is 44933."
            }
        ],
        'result': [
            {
                "thread_id": thread_id[13],
                "message": "##contain##in##5;POHs;which;region##"
            }
        ],
    },
    # 否定chatbot回答，且poh含特殊字符
    'negateAns_specialChar_data': {
        'payload': [
            {
                'thread_id': thread_id[14],
                'requisition_id': 24837,
                "message": "how to choose the department and location? i am purchasing for China Local Division."
            },
            {
                'thread_id': thread_id[14],
                'requisition_id': 24837,
                "message": "the department is not correct,i want to purchasing for Americas - Retail, Consumer Goods, Travel & Transport Market"
            }
        ],
        'result': [
            {
                "thread_id": thread_id[14],
                "message": "##contain##in##**China Local Division**;**OPS - Divisions (2R)**;which;country;city##"
            },
            {
                "thread_id": thread_id[14],
                "message": "##contain##in##multiple;departments;Americas - Retail, Consumer Goods, Travel & Transport Market;PS;OPS##"
            }
        ],
    },
})
class TestChatbotAbnormal(WebBaseTestCase):
    """
    scenario：abnormal cases
    """
    status = WebBaseTestCase.EnumStatus.Ready
    action = "chat_agent"
    tags = "main"








if __name__ == '__main__':
    from testbase.testcase import debug_run_all

    debug_run_all()