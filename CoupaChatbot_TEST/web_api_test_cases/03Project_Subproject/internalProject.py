# coding:utf-8
"""
@file: internalProject.py
@desc:get internal project code scenario
"""
from web_api_test_cases.api_test_base import WebBaseTestCase
from testbase import datadrive
from testbase.testcase import TestCase


thread_id = [WebBaseTestCase.get_thread_id() for i in range(20)]


@datadrive.DataDrive({
    'oneResult_data': {
        'payload': [
            {
                "message": "Please help me choose the project?",
                'requisition_id': 24648,
                "thread_id": thread_id[0]
            },
            {
                "message": "this is for an internal project,and i purchasing for 45569",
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
                "message": "According to **Wei Hu**'s (Employee ID **45569**) timecards, the project & subproject name he/she used recently is:\n"
                            "Project: **TW - GITS - Initiatives** - **TW - GITS - Coupa commodity-GL mapping reset**\n"
                           "Sub-project: **Billing code assistance**"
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
                "message": "this is for an internal project,and i purchasing for 10934",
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
                "message": "##contain##in##According to **Kashi Reddy**'s (Employee ID **10934**) timecards, here are some of the project & subproject names he/she used recently as follows:\n;"
                           "[Option 1]\n;Project: **TW DEC** - **IME DEC**\nSub-project: **Investments**\n;"
                           "[Option 2]\n;Project: **TW Talent Acquisition** - **Candidate Interviewing**\nSub-project: **Interview**\n##"
            }
        ]
    },
    'multipleName_data': {
        'payload': [
            {
                "message": "Please help me choose the project?",
                'requisition_id': 24648,
                "thread_id": thread_id[2]
            },
            {
                "message": "this is for an internal project,and i purchasing for wei hu",
                'requisition_id': 24648,
                "thread_id": thread_id[2]
            },
            {
                "message": "Wei Hu (45569)",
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
                "message": "##contain##in##I found a few employees named **wei hu**. Could you please provide the employee ID for the correct person?;"
                           "**Ruiwei Huang （黄睿薇）** (**46950**);**Buwei Huang （黄不为）** (**39356**);**Wei Hu** (**45569**)##"
            },
            {
                "thread_id": thread_id[2],
                "message": "According to **Wei Hu**'s (Employee ID **45569**) timecards, the project & subproject name he/she used recently is:\n"
                           "Project: **TW - GITS - Initiatives** - **TW - GITS - Coupa commodity-GL mapping reset**\n"
                           "Sub-project: **Billing code assistance**"
            }
        ]
    },
    'employeeNoFound_data': {
        'payload': [
            {
                "message": "Please help me choose the project?",
                'requisition_id': 24648,
                "thread_id": thread_id[3]
            },
            {
                "message": "this is for an internal project,and i purchasing for wakanda",
                'requisition_id': 24648,
                "thread_id": thread_id[3]
            },
        ],
        'result': [
            {
                "thread_id": thread_id[3],
                "message": "Could you let me know if this is for an internal or client project? Otherwise, if you know any other information, you can tell me too, such as a subproject name, or if you are purchasing for someone else."
            },
            {
                "thread_id": thread_id[3],
                "message": "I couldn't find any employees matching **wakanda**. Could you please provide more details or a different name?"
            }
        ]
    },
    'errorProjectType_data': {
        'payload': [
            {
                "message": "Please help me choose the project?",
                'requisition_id': 24648,
                "thread_id": thread_id[4]
            },
            {
                    "message": "this is for an TW project",
                'requisition_id': 24648,
                "thread_id": thread_id[4]
            },
        ],
        'result': [
            {
                "thread_id": thread_id[4],
                "message": "Could you let me know if this is for an internal or client project? Otherwise, if you know any other information, you can tell me too, such as a subproject name, or if you are purchasing for someone else."
            },
            {
                "thread_id": thread_id[4],
                "message": "I need to know if this is for an internal or client project. Could you please specify?"
            }
        ]
    },
})
class TestChatbotGetTimecard(WebBaseTestCase):
    """
    scenario:get internal project code from timecard by employee id
    """
    status = WebBaseTestCase.EnumStatus.Ready
    action = "chat_agent"
    tags = "main"









@datadrive.DataDrive({
    'getCoupaUser_data': {
        'payload': [
            {
                "message": "Please help me choose the project?",
                'requisition_id': 24648,
                "thread_id": thread_id[5]
            },
            {
                "message": "this is for an internal project",
                'requisition_id': 24648,
                "thread_id": thread_id[5]
            },
            {
                "message": "just for myself",
                'requisition_id': 24648,
                "thread_id": thread_id[5]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[5],
                "message": "Could you let me know if this is for an internal or client project? Otherwise, if you know any other information, you can tell me too, such as a subproject name, or if you are purchasing for someone else."
            },
            {
                "thread_id": thread_id[5],
                "message": "Could you tell me which employee this is for, or a subproject name keyword."
            },
            {
                "thread_id": thread_id[5],
                "message": "According to past requisitions, Coupa users usually buy **Corp General** using these project and subproject names:\n"
                           "[Option 1]\nProject: **TW Core Business** - **Legal**\n"
                           "Sub-project: **Ext Counsel - Corp General**\n\n"
                           "[Option 2]\nProject: **TW Core Business** - **Legal**\n"
                           "Sub-project: **Ext Counsel - Litigate/Dispute**\n"
            }
        ]
    },

    'twoRequisitionLine_errorLine_data': {
        'payload': [
            {
                "message": "Please help me choose the project?",
                'requisition_id': 7123,
                "thread_id": thread_id[7]
            },
            {
                "message": "line 4",
                'requisition_id': 7123,
                "thread_id": thread_id[7]
            },
            {
                "message": "line 2",
                'requisition_id': 7123,
                "thread_id": thread_id[7]
            },
        ],
        'result': [
            {
                "thread_id": thread_id[7],
                "message": 'Can you tell me which requisition line(basket item line) needs my help to choose the correct billing code for your purchase?\n'
                           'Line **1**: **MBP 16" SL/2.6GHZ/16GB/RP5300M/512GB**\n'
                           'Line **2**: **ACE for MBP 16-inch 36 Months Tier 2 - SAKH2ZM/A**\n'
            },
            {
                "thread_id": thread_id[7],
                "message": "Sorry, I couldn't find the requisition line you specified, could you tell me the correct one?"
            },
            {
                "thread_id": thread_id[7],
                "message": "Could you let me know if this is for an internal or client project? Otherwise, if you know any other information, you can tell me too, such as a subproject name, or if you are purchasing for someone else."
            }
        ]
    },
    'twoRequisitionLine_switchLine_data': {
        'payload': [
            {
                "message": "Please help me choose the project?",
                'requisition_id': 7123,
                "thread_id": thread_id[8]
            },
            {
                "message": "line 1",
                'requisition_id': 7123,
                "thread_id": thread_id[8]
            },
            {
                "message": "this is for an internal project,and i purchasing for 45569",
                'requisition_id': 7123,
                "thread_id": thread_id[8]
            },
            {
                "message": "line 2",
                'requisition_id': 7123,
                "thread_id": thread_id[8]
            },
            {
                "message": "this is for an internal project,and i purchasing for myself",
                'requisition_id': 7123,
                "thread_id": thread_id[8]
            },
        ],
        'result': [
            {
                "thread_id": thread_id[8],
                "message": 'Can you tell me which requisition line(basket item line) needs my help to choose the correct billing code for your purchase?\n'
                           'Line **1**: **MBP 16" SL/2.6GHZ/16GB/RP5300M/512GB**\n'
                           'Line **2**: **ACE for MBP 16-inch 36 Months Tier 2 - SAKH2ZM/A**\n'
            },
            {
                "thread_id": thread_id[8],
                "message": "Could you let me know if this is for an internal or client project? Otherwise, if you know any other information, you can tell me too, such as a subproject name, or if you are purchasing for someone else."
            },
            {
                "thread_id": thread_id[8],
                "message": "According to **Wei Hu**'s (Employee ID **45569**) timecards, the project & subproject name he/she used recently is:\n"
                           "Project: **TW - GITS - Initiatives** - **TW - GITS - Coupa commodity-GL mapping reset**\n"
                           "Sub-project: **Billing code assistance**"
            },
            {
                "thread_id": thread_id[8],
                "message": "Could you let me know if this is for an internal or client project? Otherwise, if you know any other information, you can tell me too, such as a subproject name, or if you are purchasing for someone else."
            },
            {
                "thread_id": thread_id[8],
                "message": "##contain##in##According to past requisitions, Coupa users usually buy **Warranty** using these project and subproject names:\n;"
                           "[Option 1]\n;Project: **TW TechOps - TWer Services** - **Europe - Workspaces**\nSub-project: **Service Delivery**\n;"
                           "[Option 2]\n;Project: **TW - GITS - Time codes** - **TW - GITS - General**\nSub-project: **Service Delivery**\n;"
                           "[Option 3]\n;Project: **TW - GITS - Time codes** - **TW - GITS - General Net**\nSub-project: **Service-Delivery**\n;"
                           "[Option 4]\n;Project: **TW TechOps - TWer Services** - **APAC Workspaces**\nSub-project: **Service Delivery**\n;"
                           "[Option 5]\n;Project: **TW TechOps - TWer Services** - **Latin America - Workspaces**\nSub-project: **Service Delivery**\n##"
            }
        ]
    },
})
class TestChatbotGetRequisition(WebBaseTestCase):
    """
    scenario:get internal project code from timecard by requisition line
    """
    status = WebBaseTestCase.EnumStatus.Ready
    action = "chat_agent"
    tags = "main"









@datadrive.DataDrive({
    #get project by subproject keywords,return one result
    'findSubproject_data': {
        'payload': [
            {
                "message": "Please help me choose the project?",
                'requisition_id': 24648,
                "thread_id": thread_id[9]
            },
            {
                "message": "this is for an internal project,i purchasing for 10004,and subproject is Account Expansion",
                'requisition_id': 24648,
                "thread_id": thread_id[9]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[9],
                "message": "Could you let me know if this is for an internal or client project? Otherwise, if you know any other information, you can tell me too, such as a subproject name, or if you are purchasing for someone else."
            },
            {
                "thread_id": thread_id[9],
                "message": "According to the subproject you provided, the project name is:\n"
                           "Project: **TW Investment** - **Retail**\n"
                           "Sub-project: **Account Expansion**"
            }
        ]
    },
    # answer an error subproject, return no result
    'errSubproject_noFound_data': {
        'payload': [
            {
                "message": "Please help me choose the project?",
                'requisition_id': 24648,
                "thread_id": thread_id[10]
            },
            {
                "message": "this is for an internal project,and subproject is wakanda",
                'requisition_id': 24648,
                "thread_id": thread_id[10]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[10],
                "message": "Could you let me know if this is for an internal or client project? Otherwise, if you know any other information, you can tell me too, such as a subproject name, or if you are purchasing for someone else."
            },
            {
                "thread_id": thread_id[10],
                "message": "We can't find any project through the subproject name you provided. Please check if the subproject name **wakanda** is right."
            }
        ]
    },
#get project by subproject keywords,return account for select,get result
    'askAccount_data': {
        'payload': [
            {
                "message": "Please help me choose the project?",
                'requisition_id': 24648,
                "thread_id": thread_id[11]
            },
            {
                "message": "this is for an internal project,i purchasing for 10004,and subproject is GCP AWS",
                'requisition_id': 24648,
                "thread_id": thread_id[11]
            },
            {
                "message": "TW - GITS - Time codes",
                'requisition_id': 24648,
                "thread_id": thread_id[11]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[11],
                "message": "Could you let me know if this is for an internal or client project? Otherwise, if you know any other information, you can tell me too, such as a subproject name, or if you are purchasing for someone else."
            },
            {
                "thread_id": thread_id[11],
                "message": "According to the subproject **GCP AWS**, we found more than 5 projects. These projects belong to the accounts as follows. Please choose 1 account if you know:\n"
                           "1. **TW - GITS - Time codes**\n"
                           "2. **TW TechOps - TWer Services**\n"
            },
            {
                "thread_id": thread_id[11],
                "message": "##contain##in##According to the subproject you provided and the account you chose, the project names are as follows:\n;"
                           "[Option 1]\n;Project: **TW - GITS - Time codes** - **TW - GITS - General Global**\nSub-project: **GCP AWS - Security**\n;"
                           "[Option 2]\n;Project: **TW - GITS - Time codes** - **TW - GITS - General Global**\nSub-project: **GCP AWS -Observability**\n;"
                           "[Option 3]\n;Project: **TW - GITS - Time codes** - **TW - GITS - General Global**\nSub-project: **GCP AWS -Optimization**\n##"
            }
        ]
    },
#get project by subproject keywords,return account for select,answer error account
    'askAccount_returnErrMsg_data': {
        'payload': [
            {
                "message": "Please help me choose the project?",
                'requisition_id': 24648,
                "thread_id": thread_id[12]
            },
            {
                "message": "this is for an internal project,i purchasing for 10004,and subproject is GCP AWS",
                'requisition_id': 24648,
                "thread_id": thread_id[12]
            },
            {
                "message": "wakanda",
                'requisition_id': 24648,
                "thread_id": thread_id[12]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[12],
                "message": "Could you let me know if this is for an internal or client project? Otherwise, if you know any other information, you can tell me too, such as a subproject name, or if you are purchasing for someone else."
            },
            {
                "thread_id": thread_id[12],
                "message": "According to the subproject **GCP AWS**, we found more than 5 projects. These projects belong to the accounts as follows. Please choose 1 account if you know:\n"
                           "1. **TW - GITS - Time codes**\n"
                           "2. **TW TechOps - TWer Services**\n"
            },
            {
                "thread_id": thread_id[12],
                "message": "According to the subproject **GCP AWS**, we found more than 5 projects. These projects belong to the accounts as follows. Please choose 1 account if you know:\n"
                           "1. **TW - GITS - Time codes**\n"
                           "2. **TW TechOps - TWer Services**\n"
            },
        ]
    },
#get project by subproject keywords,found account more than 5 , narrow down account by department(requisition header data department is Finance)
    'accountMore5_findByDept_data': {
        'payload': [
            {
                "message": "Please help me choose the project?",
                'requisition_id': 354,
                "thread_id": thread_id[13]
            },
            {
                "message": "this is for an internal project,i purchasing for 10004,and subproject is AI",
                'requisition_id': 354,
                "thread_id": thread_id[13]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[13],
                "message": "Could you let me know if this is for an internal or client project? Otherwise, if you know any other information, you can tell me too, such as a subproject name, or if you are purchasing for someone else."
            },
            {
                "thread_id": thread_id[13],
                "message": "##contain##in##According to the subproject you provided, the project names are as follows:\n;"
                           "[Option 1]\n;Project: **TW Finance** - **Insurance Proceeds**\nSub-project: **Fiduciary Duty Claims**\n;"
                           "[Option 2]\n;Project: **TW Finance** - **Insurance Proceeds**\nSub-project: **Appraisal Demands**\n;"
                           "[Option 3]\n;Project: **TW Finance** - **Litigation Fees**\nSub-project: **Fiduciary Duty Claims**\n;"
                           "[Option 4]\n;Project: **TW Finance** - **Litigation Fees**\nSub-project: **Appraisal Demands**\n##"
            }
        ]
    },
#get project by subproject keywords,found subproject more than 5 , narrow down by location(requisition header data location is UK)
    'subProMore5_findByLocation_data': {
        'payload': [
            {
                "message": "Please help me choose the project?",
                'requisition_id': 354,
                "thread_id": thread_id[14]
            },
            {
                "message": "this is for an internal project,i purchasing for 10004,and subproject is assignment expenses",
                'requisition_id': 354,
                "thread_id": thread_id[14]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[14],
                "message": "Could you let me know if this is for an internal or client project? Otherwise, if you know any other information, you can tell me too, such as a subproject name, or if you are purchasing for someone else."
            },
            {
                "thread_id": thread_id[14],
                "message": "##contain##in##According to the subproject you provided and your requisition header’s location, the project names are as follows:\n;"
                           "[Option 1]\n;Project: **TW Mobility** - **Relocation to Australia**\nSub-project: **Intl assignment expenses**\n;"
                           "[Option 2]\n;Project: **TW Mobility** - **Relocation within Australia**\nSub-project: **Assignment expenses**\n##"
            }
        ]
    },
#get project by subproject keywords,found subproject more than 5 , find project by all user's requisition line data
    'findByRequisition_allUser_data': {
        'payload': [
            {
                "message": "Please help me choose the project?",
                'requisition_id': 354,
                "thread_id": thread_id[15]
            },
            {
                "message": "this is for an internal project,i purchasing for 10004,and subproject is Market Development",
                'requisition_id': 354,
                "thread_id": thread_id[15]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[15],
                "message": "Could you let me know if this is for an internal or client project? Otherwise, if you know any other information, you can tell me too, such as a subproject name, or if you are purchasing for someone else."
            },
            {
                "thread_id": thread_id[15],
                "message": "##contain##in##According to the information given and Coupa users' historical requisitions, we found many project names that match your needs. These are the last five project names used:\n;"
                           "[Option 1]\n;Project: **TW Market Development** - **All Markets - APAC**\nSub-project: **Market Development**\n;"
                           "[Option 2]\n;Project: **TW Market Development** - **Accelerate - SEAANZ**\nSub-project: **Market Development**\n;"
                           "[Option 3]\n;Project: **TW Market Development** - **Public Service - SEAANZ**\nSub-project: **Market Development**\n;"
                           "[Option 4]\n;Project: **TW Market Development** - **BFSI - SEAANZ**\nSub-project: **Market Development**\n;"
                           "[Option 5]\n;Project: **TW Market Development** - **Katalyst Division - SEAANZ**\nSub-project: **Market Development**\n##"

            }
        ]
    },
#get project by subproject keywords,found subproject more than 5 , find project by owner's history requisition line data
    'findByRequisition_owner_data': {
        'payload': [
            {
                "message": "Please help me choose the project?",
                'requisition_id': 354,
                "thread_id": thread_id[16]
            },
            {
                "message": "this is for an internal project,i purchasing for 10004,and subproject is Service Delivery",
                'requisition_id': 354,
                "thread_id": thread_id[16]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[16],
                "message": "Could you let me know if this is for an internal or client project? Otherwise, if you know any other information, you can tell me too, such as a subproject name, or if you are purchasing for someone else."
            },
            {
                "thread_id": thread_id[16],
                "message": "According to the information given and your historical requisitions, we found this project name matches your need:\n"
                           "Project: **TW TechOps - TWer Services** - **Europe - Workspaces**\nSub-project: **Service Delivery**"
            }
        ]
    },
#get project by subproject keywords,found subproject more than 5 , only return the 5 data, and reminder user to search for account
    'subProMore5_reminderUser_data': {
        'payload': [
            {
                "message": "Please help me choose the project?",
                'requisition_id': 354,
                "thread_id": thread_id[17]
            },
            {
                "message": "this is for an internal project,i purchasing for 10004,and subproject is AEM",
                'requisition_id': 354,
                "thread_id": thread_id[17]
            },
            {
                "message": "TW TechOps - Global IT",
                'requisition_id': 354,
                "thread_id": thread_id[17]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[17],
                "message": "Could you let me know if this is for an internal or client project? Otherwise, if you know any other information, you can tell me too, such as a subproject name, or if you are purchasing for someone else."
            },
            {
                "thread_id": thread_id[17],
                "message": "##contain##in##According to the subproject **AEM**, we found more than 5 projects. These projects belong to the accounts as follows. Please choose 1 account if you know:;"
                           "**TW - GITS - Time codes**;**TW TechOps - Global IT**;**TW Investment**##"
            },
            {
                "thread_id": thread_id[17],
                "message": "##contain##in##According to the Subproject **AEM**, we found more than 5 projects. Please search for account **TW TechOps - Global IT** in the project segment to identify the correct project. We only display 5 results as follows:\n;"
                           "[Option 1]\n;Project: **TW TechOps - Global IT** - **GTM - Content Experience**\nSub-project: **AEM - CMS**\n;"
                           "[Option 2]\n;Project: **TW TechOps - Global IT** - **GTM - Content Experience**\nSub-project: **AEM - CMS-SD**\n;"
                           "[Option 3]\n;Project: **TW TechOps - Global IT** - **GTM - Content Experience**\nSub-project: **AEM - Decoder**\n;"
                           "[Option 4]\n;Project: **TW TechOps - Global IT** - **GTM - Content Experience**\nSub-project: **AEM - Glass Report**\n;"
                           "[Option 5]\n;Project: **TW TechOps - Global IT** - **GTM - Content Experience**\nSub-project: **AEM - Online Assessment Tool**\n##"
            }
        ]
    },
#get project by subproject keywords and timecard,return the intersection date
    'subprojectTimecard_intersection_data': {
        'payload': [
            {
                "message": "Please help me choose the project?",
                'requisition_id': 354,
                "thread_id": thread_id[18]
            },
            {
                "message": "this is for an internal project,i purchasing for 10100,and subproject is BAU",
                'requisition_id': 354,
                "thread_id": thread_id[18]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[18],
                "message": "Could you let me know if this is for an internal or client project? Otherwise, if you know any other information, you can tell me too, such as a subproject name, or if you are purchasing for someone else."
            },
            {
                "thread_id": thread_id[18],
                "message": "According to the subproject **BAU** and the **Shyam Chary**'s (Employee ID **10100**) timecard, the project and the subproject name may be:\n"
                           "Project: **TW Serviceline** - **Serviceline Operations**\nSub-project: **BAU**"
            }
        ]
    },
#get project by subproject keywords and timecard,subproject not found,return the timecard date and reminder user
    'subprojectNotFound_getTimecard_data': {
        'payload': [
            {
                "message": "Please help me choose the project?",
                'requisition_id': 354,
                "thread_id": thread_id[19]
            },
            {
                "message": "this is for an internal project,i purchasing for 10007,and subproject is wakanda",
                'requisition_id': 354,
                "thread_id": thread_id[19]
            }
        ],
        'result': [
            {
                "thread_id": thread_id[19],
                "message": "Could you let me know if this is for an internal or client project? Otherwise, if you know any other information, you can tell me too, such as a subproject name, or if you are purchasing for someone else."
            },
            {
                "thread_id": thread_id[19],
                "message": "We can't find any project through the subproject **wakanda** you provided. According to **Michael Aguilar**'s (Employee ID **10007**) timecards, the project & subproject name he/she used recently is:\n"
                           "Project: **TW People** - **Operations**\nSub-project: **Global**"
            }
        ]
    },
})
class TestChatbotGetSubproject(WebBaseTestCase):
    """
    scenario:get internal project code from subproject、 requisitions 、timecard
    """
    status = WebBaseTestCase.EnumStatus.Ready
    action = "chat_agent"
    tags = "main"








if __name__ == '__main__':
    from testbase.testcase import debug_run_all

    debug_run_all()