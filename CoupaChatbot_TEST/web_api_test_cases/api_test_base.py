# coding:utf-8
import json
import random
import string
import time
import requests
from datetime import datetime, timedelta, time as dtime
from testlib.user_token import _jwt_token
import uuid
from testbase.conf import settings
from testbase.testcase import TestCase

_HTTP_SCHEMA = settings.get("HTTP_SCHEMA")
_HOST = settings.get("HOST")

_SESSION = requests.session()



def compare_dict_result(exp_dict, act_dict, diff_list, p_key=None):
    for key in exp_dict:
        _tmp_key_name = "{}{}".format("%s=>" % p_key.encode("utf-8") if p_key else "", key.encode("utf-8"))
        if key not in act_dict:
            diff_list.append({_tmp_key_name: "no-key"})
            continue
        if isinstance(exp_dict[key], dict) and isinstance(act_dict[key], dict):
            compare_dict_result(exp_dict[key], act_dict[key], diff_list, _tmp_key_name)
        elif exp_dict[key] != act_dict[key]:
            exp_val = exp_dict[key]
            act_val = act_dict[key]

            # 增加 string 场景 部分 string的匹配验证
            if isinstance(exp_val, str) and isinstance(act_val, str) \
                    and len(exp_val) >= 3 and exp_val in act_val:
                continue

            # 对比 list中的值
            if isinstance(exp_val, list) and isinstance(act_val, list):
                tmp_list_compare_dict = False

                # todo: 针对列表中的dict 做排序， 暂时hardcode 针对 id， 后续想版本判断一些 sort keyword

                try:
                    exp_val = sorted(exp_val, key=lambda x: x['id'])
                    act_val = sorted(act_val, key=lambda x: x['id'])
                except (KeyError, TypeError, ValueError):
                    pass

                if len(exp_val) == len(act_val):
                    for i in range(len(exp_val)):
                        if isinstance(exp_val[i], dict) and isinstance(act_val[i], dict):
                            compare_dict_result(exp_val[i], act_val[i], diff_list, _tmp_key_name)
                            tmp_list_compare_dict = True
                if tmp_list_compare_dict:
                    continue

            tmp_rst = compare_detail_result(exp_val, act_val)
            if tmp_rst is None:
                continue

            # print("debug-1", repr(exp_dict[key]), type(exp_dict[key]))
            # print("debug-2", repr(act_dict[key]), type(act_dict[key]))
            # print("debug-3", str(act_dict[key]) == exp_dict[key])
            diff_list.append({_tmp_key_name: "{} exp: {} , act: {}".format(
                tmp_rst,
                exp_dict[key].encode("utf-8") if isinstance(exp_dict[key], str) else exp_dict[key],
                act_dict[key].encode("utf-8") if isinstance(act_dict[key], str) else act_dict[key],
            )})
    return diff_list


def compare_detail_result(exp_value, act_value):
    """
    如果符合用例约定逻辑，则返回True
    "data": {
        "cpu": 0.225,   # ##float##>##0##
        # "timestamp": "2023-04-26T01:50:06.375Z"
    }
    类似 cpu， timestamp  这种变化的值， 约定验证具体逻辑 用 ##{type}##{opera}##{value}##
        例子： ##int##>=##1##
              ##unicode##in##/xxxx=/##  actual: xxxx=mmm.tar.gz
    其中
    {type} 是必选项，
        表示验证value的类型， 如 int，float, str, list, 等。
        还有一种特殊的值 exist, 只判断存在key。
        例子： ##exist##
        contain,判断字符串是否存在,多个字符串用;进行分隔
        例子：##contain##in##OPS - Division Accelerate (27);Shanghai(0604-CNBSU)##

    {opera} {value} 是联动的，
        opera 是 >, = ,<。
        value 是 某个具体的值。 如果是list，则比较 len(list)
        例子 ##>##0## 联动的结果 是 act_value > 0

    return value:
        - None 表示是验证通过
        - "-"  表示 不符合约定
        - "xx" 表示(非空) 具体的验证错误
    """
    if not exp_value.startswith("##") or not exp_value.endswith("##"):
        return "-"

    exp_list = [x for x in exp_value.split("##") if x]
    if len(exp_list) not in [1, 3]:
        return u"exp的有效位数不对,应该是1位或3位"

    exp_type = exp_list[0].lower()
    if exp_type == 'exist':
        return None

    exp_opera, exp_real_value = exp_list[1:3]

    if exp_type == 'contain':
        compare_format = check_all_substrings_present([x for x in exp_real_value.split(";") if x], act_value, exp_opera)
        if compare_format:
            return None
        else:
            return "act_data are not match exp_data"

    elif not isinstance(act_value, eval(exp_type)):
        if exp_type in ["int", "float"] and not isinstance(act_value, (int, float)):
            return "exp_type is {}, act_type is {}".format(exp_type, type(act_value))
    if len(exp_list) == 1:
        return None



    compare_format = None

    if exp_opera == "=":
        exp_opera = "=="

    if exp_type in ["int", "float"]:
        compare_format = "{}{}{}".format(act_value, exp_opera, exp_real_value)
    elif exp_type in ["list"]:
        compare_format = "{}{}{}".format(len(act_value), exp_opera, exp_real_value)
    elif exp_type in ["unicode"]:
        compare_format = "'{}'{}'{}'".format(exp_real_value, exp_opera, act_value)

    if compare_format and eval(compare_format):
        return None

    return "Warning: can't compare the detail results, please check manually"


def check_all_substrings_present(expected, actual, exp_opera ):
    """
    in表示检查expected数组中的所有字符串是否都作为子字符串存在于actual中
    not in表示检查actual中是否有expected额外不需要的返回
    """
    if not expected:
        return False

    if exp_opera == "in":
        return all(item.lower() in actual.lower() for item in expected)
    elif exp_opera == "not in":
        return not any(item.lower() in actual.lower() for item in expected)
    return False



class WebBaseTestCase(TestCase):
    """
    Api Base Test Case
    """
    url_format = "{}://{}/{{}}".format(_HTTP_SCHEMA, _HOST)
    method = "POST"
    action = ""
    payload = ""
    is_json = True
    session = _SESSION

    owner = "wei hu"
    status = TestCase.EnumStatus.Suspend
    priority = TestCase.EnumPriority.BVT
    timeout = 2
    tags = "MAIN"

    def pre_test(self):
        print("run case: {}".format(self.test_name))

    def run_test(self):
        ret_exps = self.casedata.get("result", None)
        data_payloads = self.casedata.get("payload", None)
        for ids, ret_exp in enumerate(ret_exps):
            ret_req = self.request_action(data_payload=data_payloads[ids])

            if ret_exp:
                diff_values = self.response_check_json(
                    exp_resp=ret_exp,
                    act_resp=ret_req.json()
                )
                self.assert_("result check: {}".format(diff_values), not diff_values)
            else:
                self.assert_("NOT FIND expect result!", False)


    def update_header(self):
        headers = {
            "x-user-token": _jwt_token
        }
        return self.session.headers.update(headers)

    def request_action(self, data_payload, action=None, file= None):
        req_url = self.url_format.format(action) if action else self.url_format.format(self.action)
        # req_url = self.url_format.format(self.action)
        self.log_info("req_url: '%s'" % req_url)

        if self.is_json and not file:
            _payload = json.dumps(data_payload)
        else:
            _payload = data_payload
        self.startStep("request_action => req url: '%s'" % req_url)
        self.log_info(u"注意：下面的payload 和result 用于调试")
        self.log_info("payload: '%s'" % _payload)

        self.update_header()
        # self.log_info("headers: '%s'" % self.session.headers)

        if self.method == "GET":
            ret = self.session.get(url=req_url, params=_payload, verify=False)
        else:
            if file:
                ret = self.session.post(url=req_url, data=_payload, files=file, verify=False)
            else:
                ret = self.session.post(url=req_url, data=_payload, verify=False)
        self.log_info("response result : '%s'" % ret.text)
        # self.log_info("response result json : '%s'" % json.dumps(ret.json(), indent=4, ensure_ascii=False))
        print("")  # just add empty line in cmd output
        return ret

    def response_check_json(self, exp_resp, act_resp):
        """
        exp_resp: case expected dict values
        act_resp: RESPONSE object
        is_text:
        """
        self.startStep("response_check_json => exp vs. act ")
        self.log_info("exp_resp and type: '{}', '{}'".format(exp_resp, type(exp_resp)))
        self.log_info("act_resp and type: '{}', '{}'".format(act_resp, type(act_resp)))

        ret_exp = exp_resp
        ret_act = act_resp

        if isinstance(ret_exp, dict) and isinstance(ret_act, dict):
            diff_values = []
            compare_dict_result(ret_exp, ret_act, diff_values)
            return diff_values
        return ["ret_exp vs. ret_act, type is NOT SAME: ", ret_exp, ret_act]


    @staticmethod
    def get_today_time(is_00=0, delta_days=0, is_date=False, delta_second=0):
        if is_date:
            return (datetime.now() + timedelta(days=delta_days)).strftime("%Y-%m-%d")
        if delta_second:
            return (datetime.now() + timedelta(seconds=delta_second)).strftime("%Y-%m-%d %H:%M:%S")
        return (datetime.now() + timedelta(days=delta_days)). \
            strftime("%Y-%m-%d {}".format("00:00:00" if is_00 else "%H:%M:%S"))

    @staticmethod
    def get_linux_time(is_00=0, delta_days=0):
        if is_00:
            now, now_ux = datetime.now(), time.time()
            return int(now_ux - (now - datetime.combine(now.date(), dtime.min) - timedelta(
                days=delta_days)).total_seconds()) * 1000
        return int(time.time() * 1000)


# 返回形如2025-02-11T12:34:56.789Z格式的时间
    @staticmethod
    def get_utc_time(is_00=0, delta_days=0):
        return (datetime.now() + timedelta(days=delta_days)). \
                   strftime("%Y-%m-%dT{}".format("00:00:00.000000" if is_00 else "%H:%M:%S.%f"))[:-3] + "Z"


    @staticmethod
    def get_random_name(start=10, end=-1):
        if start <= 0:
            start = 10
        if end < start:
            end = start + 1
        return ''.join(random.sample(string.ascii_letters + string.digits, random.randint(start, end)))



    @staticmethod
    def generate_random_string(length):
        """
        随机生成指定长度字符串
        """
        letters = string.ascii_letters + string.digits
        return ''.join(random.choice(letters) for _ in range(length))


    @staticmethod
    def get_thread_id():
        """
        生成一个thread_id
        """
        return str(uuid.uuid4())