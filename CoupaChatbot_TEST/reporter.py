# coding:utf-8
"""
@file: reporter.py
@time: 2023/5/18 17:35
@desc: collect test pass results
"""

import argparse
import json
import os
import xml.etree.ElementTree as et
from datetime import datetime
from functools import reduce

from testlib.html_email import send_mail

REPORT_SEND_TO = 'wei.hu@thoughtworks.com'


def deep_dict_get_value(dictionary, *keys):
    def red_func(d, key):
        if not d:
            return None

        if isinstance(key, int):
            return d[key]
        else:
            return d.get(key)

    return reduce(red_func, keys, dictionary)


class QTAReporter:
    """
    qtaf result parse and send result by mail & rtx
    """

    def __init__(self, send_to, test_version, report_fpath, is_detail_info=True):
        self.send_to = send_to
        self.report_name = "chatbot接口自动化"

        self.host_name = ''
        self.os = ''
        self.stime = ''
        self.etime = ''
        self.duration = ''

        self.total_cnt = 0
        self.pass_cnt = 0
        self.fail_cnt = 0
        self.pass_rate = "0.0%"
        self.is_succeed = False
        self.result_html = ''

        self.is_detail = is_detail_info
        self.pass_cases = []
        self.fail_cases = []
        if not os.path.isfile(report_fpath):
            raise IOError("Error: Can't find file {}".format(report_fpath))

        self.report_root = os.path.dirname(report_fpath)

        _, ext = os.path.splitext(report_fpath)
        if ext == '.json':
            self.json_result_parse(report_fpath)
        elif ext == '.xml':
            self.xml_result_parse(report_fpath)

        if self.stime == '':
            raise Exception("Can't parse any result:{}".format(report_fpath))

        self.subject = "【{0}】[{1}] Test Results @{2}".format(
            "Pass" if self.is_succeed else "Fail",
            self.report_name,
            self.stime)



    def json_result_parse(self, js_path):

        def get_fail_case_detail_info(detail_result_json):
            fail_steps = []
            with open(detail_result_json, 'r') as f:
                fail_report = json.load(f)

            if len(fail_report['steps']) == 3:
                fail_steps.append(fail_report['steps'][1]['name'])
                fail_steps.append(fail_report['steps'][1]['logs'][1]['message'])
                fail_steps.append(fail_report['steps'][2]['logs'][0]['message'])
                fail_steps.append(fail_report['steps'][1]['logs'][3]['message'])

            else:
                for step in fail_report['steps'][1:]:
                    fail_steps.append(u"--- step:{} ---".format(step['name']))
                    for log in step['logs']:
                        fail_steps.append(log['message'])
            return "<br/><br/>".join(fail_steps)

        with open(js_path, 'r') as f:
            json_report = json.load(f)

        self.host_name = deep_dict_get_value(json_report, *['summary', 'environment', 'hostname', ])
        self.os = deep_dict_get_value(json_report, *['summary', 'environment', 'os', ])

        self.is_succeed = deep_dict_get_value(json_report, *['summary', 'succeed'])

        self.result_html = '<span style="color:green">Pass</span>' if self.is_succeed else \
            '<span style="color:red">Fail</span>'
        # self.total_cnt = deep_dict_get_value(json_report, *['summary', 'testcase_total_run'])
        self.total_cnt = deep_dict_get_value(json_report, *['summary', 'testcase_total_count'])
        self.pass_cnt = deep_dict_get_value(json_report, *['summary', 'testcase_passed'])
        self.fail_cnt = int(self.total_cnt) - int(self.pass_cnt)
        self.pass_rate = "%.2f" % (float(self.pass_cnt * 100) / float(self.total_cnt))

        self.stime = deep_dict_get_value(json_report, *['summary', 'start_time'])
        self.etime = deep_dict_get_value(json_report, *['summary', 'end_time'])
        self.duration = (datetime.strptime(self.etime, "%Y-%m-%d %H:%M:%S") -
                         datetime.strptime(self.stime, "%Y-%m-%d %H:%M:%S")).total_seconds()

        self.pass_cases = []
        self.fail_cases = []
        tmp_fail_cases = json_report['failed_tests']
        for k, v in tmp_fail_cases.items():
            failed_detail_result_json = os.path.join(self.report_root, v['records'][0])  # todo: records 是list 后续处理

            if self.is_detail:
                self.fail_cases.append([k, v['failed_info'], get_fail_case_detail_info(failed_detail_result_json)])
            else:
                self.fail_cases.append([k, v['failed_info']])

        tmp_pass_cases = json_report['passed_tests']
        for k, v in tmp_pass_cases.items():
            self.pass_cases.append([k])


    def xml_result_parse(self, xml_path):

        def get_fail_msg(xml_dir, xml_log):
            xml_log_fpath = os.path.join(xml_dir, xml_log)
            error_tree = et.parse(xml_log_fpath)
            # error_tree = et.parse('./results/web_api_test_cases.04more.05account.03_auth_manage.
            # TestAuthInterfaceIGetRolesByCreatorDD_empty_id_20230529_180826195.xml')

            fail_msg = ''
            fail_steps = []

            for fail_step in error_tree.findall("STEP[@result='False']"):
                fail_step_error = fail_step.find('ERROR')
                fail_msg += fail_step_error.text
                try:
                    fail_msg += "<br/>" + "<br/>".join(fail_step_error.find('EXCEPT').text.split('\n'))
                except AttributeError:
                    pass

            if len(error_tree.findall("STEP")) == 3:
                fail_steps.append(error_tree.findall("STEP")[1].get('title'))
                try:
                    fail_steps.append(error_tree.findall("STEP")[1].findall("INFO")[1].text)
                    fail_steps.append(error_tree.findall("STEP")[2].findall("INFO")[0].text)
                    fail_steps.append(error_tree.findall("STEP")[1].findall("INFO")[3].text)
                except IndexError:
                    pass
            else:
                for _step in error_tree.findall("STEP")[1:]:
                    fail_steps.append(u"--- step:{} ---".format(_step.get('title')))
                    for _info in _step.findall("INFO"):
                        fail_steps.append(_info.text)

            return fail_msg, "<br/><br/>".join(fail_steps)

        xml_full_path = os.path.realpath(xml_path)
        xml_dir = os.path.dirname(xml_full_path)

        tree = et.parse(xml_full_path)

        self.host_name = tree.find('TestEnv/PC').text
        self.os = tree.find('TestEnv/OS').text

        self.stime = tree.find('RunTime/StartTime').text
        self.etime = tree.find('RunTime/EndTime').text
        self.duration = tree.find('RunTime/Duration').text

        try:
            # self.duration = (datetime.strptime(self.duration, '%H:%M:%S') - datetime(1900, 1, 1)).total_seconds()
            self.duration = (datetime.strptime(self.etime, "%Y-%m-%d %H:%M:%S") -
                             datetime.strptime(self.stime, "%Y-%m-%d %H:%M:%S")).total_seconds()
        except ValueError as ve:
            print("Warning: xml convert duration time wrong: ", ve.message)

        p_nodes = tree.findall("TestResult[@result='True']")
        f_nodes = tree.findall("TestResult[@result='False']")

        self.pass_cnt = len(p_nodes)
        self.fail_cnt = len(f_nodes)
        self.total_cnt = self.pass_cnt + self.fail_cnt
        self.pass_rate = "%.2f" % (float(self.pass_cnt * 100) / float(self.total_cnt))

        if self.total_cnt:
            self.pass_rate = "%.2f" % (float(self.pass_cnt * 100) / float(self.total_cnt))

        self.is_succeed = self.fail_cnt == 0
        self.result_html = '<span style="color:green">Pass</span>' if self.is_succeed else \
            '<span style="color:red">Fail</span>'

        self.pass_cases = []
        self.fail_cases = []

        for case in p_nodes:
            self.pass_cases.append([case.attrib['name']])

        for case in f_nodes:
            f_msg, f_detail_info = get_fail_msg(xml_dir, case.attrib['log'])
            if self.is_detail:
                self.fail_cases.append([case.attrib['name'], f_msg, f_detail_info])
            else:
                self.fail_cases.append([case.attrib['name'], f_msg])



    def send_report_mail(self, receiver=None):
        self.pass_cases.sort()
        self.fail_cases.sort()
        if receiver:
            self.send_to = receiver

        contentdic={}
        contentdic["usetime"] = '<p>测试耗时:{0}秒 ({1}~{2})</p>\n'.format(self.duration, self.stime, self.etime)
        contentdic["passrate"] = '<h1>测试结果:{0}, 通过率:{1}%({2}/{3})</h1>\n'.format(self.result_html, self.pass_rate, self.pass_cnt, self.total_cnt)
        if self.is_succeed:
            contentdic["failcontent"] = "无"
        else:
            contentdic["failcontent"] = self.fail_cases

        if self.pass_cnt == 0:
            contentdic["passcontent"] = "无"
        else:
            contentdic["passcontent"] = self.pass_cases

        send_mail(sendto=self.send_to, contentdic=contentdic, title=self.subject)





if __name__ == '__main__':

    # normal
    parser = argparse.ArgumentParser(description="API Test Cases")

    parser.add_argument("-t", "--to", default=REPORT_SEND_TO,
                        help=" test result information receiver, split with ',' \n" +
                             "e.g. python reporter.py -t xxx")

    parser.add_argument("-p", "--path", default=r"./results/test_result.json",
                        help=" test result file path\n" +
                             "e.g. python reporter.py -p ./results/test_result.json")

    # parser.add_argument("-n", "--name", default="WEB_API", required=True,
    #                     help=" reporter name, WEB_API or BLOCK_TEST \n" +
    #                          "e.g. python reporter.py -n BLOCK_TEST")

    parser.add_argument("-d", "--detail", required=False, action="store_false",
                        help=" reporter list detail info in email or not. default to list all info \n" +
                             "e.g. python reporter.py -d")

    parser.add_argument("-v", "--version", default=None, required=True,
                        help="yujie version \n" + "e.g. python reporter.py -v 2.1.5.3.761.3")

    args = parser.parse_args()
    REPORT_SEND_TO = args.to
    test_result_path = args.path
    version = args.version
    is_detail = args.detail

    # print("debug: is_detail:{}, name:{}".format(is_detail, REPORT_NAME))

    qtaf_r = QTAReporter(REPORT_SEND_TO, version, test_result_path, is_detail_info=is_detail, )
    # print("{} ({}/{})".format(qtaf_r.pass_rate, qtaf_r.pass_cnt, qtaf_r.total_cnt))
    # print(qtaf_r.fail_cases)
    qtaf_r.send_report_mail()
    # qtaf_r.send_report_rtx()
