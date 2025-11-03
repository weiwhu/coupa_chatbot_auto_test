# coding:utf-8
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from testbase.conf import settings

_SENDER_EMAIL = settings.get("SENDER_EMAIL")
_EMAIL_PASSWORD = settings.get("EMAIL_PASSWORD")
def generate_html_body(contentdic):
    # 创建内容模版
    usetime = contentdic["usetime"]
    passrate = contentdic["passrate"]

    if contentdic["failcontent"] == '无':
        fail_content = '<p>无</p>'
    else:
        html = ""
        for fcontent in contentdic["failcontent"]:
            html += "  <tr>\n"
            for _ in fcontent:
                html += '<td>{}</td>\n'.format(_)
            html += "  </tr>\n"
        fail_content = f"""
            <table>
              <thead>
                <tr>
                  <th>用例名称</th>
                  <th>错误信息</th>
                  <th>详细信息</th>
                </tr>
              </thead>
              <tbody>
                {html}
              </tbody>
            </table>
            """

    if contentdic["passcontent"] == '无':
        pass_content = "<p>无</p>"
    else:
        tr2 = ''
        for pcontent in contentdic["passcontent"]:
            tr2 += '<tr><td>{}</td></tr>\n'.format(pcontent)
        pass_content = f"""
            <table>
              <thead>
                <tr>
                  <th>用例名称</th>
                </tr>
              </thead>
              <tbody>
                {tr2}
              </tbody>
            </table>
            """
    # 拼接内容
    body = f"""
        <html>
          <head>
            <style>
              .highlightg {{background-color: green; font-weight: bold;}}
              .highlightr {{background-color: red; font-weight: bold;}}
              table {{
                    width: 100%;
                    border-collapse: collapse;
                }}
                table, th, td {{
                    border: 1px solid black;
                }}
                th, td {{
                    padding: 8px;
                    text-align: left;
                }}
                th {{
                    background-color: #f2f2f2;
                }}
            </style>
          </head>
          <body>
            {passrate}
            {usetime}
            <h2 class="highlightr">Fail用例列表</h2>
            {fail_content}
            <h2 class="highlightg">Pass用例列表</h2>
            {pass_content}
          </body>
        </html>
        """
    return body



def send_mail(title, contentdic, sendto):
    # 邮件发送方和接收方的电子邮件地址
    message = MIMEMultipart()
    message["From"] = _SENDER_EMAIL
    message["To"] = sendto
    message["Subject"] = title

    body = generate_html_body(contentdic)

    # 邮件正文
    message.attach(MIMEText(body, "html", 'utf-8'))


    email_username = _SENDER_EMAIL
    email_password = _EMAIL_PASSWORD

    # 连接到SMTP服务器并发送邮件
    try:
        server = smtplib.SMTP_SSL("smtp.qq.com", 465)
        server.login(email_username, email_password)
        server.sendmail(_SENDER_EMAIL, sendto, message.as_string())
        print("邮件发送成功")
    except Exception as e:
        print("邮件发送失败:", e)
    finally:
        server.quit()


if __name__ == '__main__':
    contentdic = {'usetime': '<p>测试耗时:10秒 (2025-01-21 11:48:17~2025-01-21 11:48:17)</p>\n',
                  'passrate': '<p>测试结果:Fail, 通过率:0.00%(0/1)\n', 'failcontent': [
            ['web_api_test_cases.01ProjectOtherPage.Overview.TestxmslTjByXzqh/normal_data',
             u'\n            run_test\u6267\u884c\u5931\u8d25\n            <br/>Traceback (most recent call last):<br/>  File "/Library/Frameworks/Python.framework/Versions/2.7/lib/python2.7/site-packages/testbase/testcase.py", line 1027, in _thread_run<br/>    task_result = getattr(self._testcase, it)()<br/>  File "/Users/huwei/Desktop/\u5149\u8c37\u4fe1\u606f/\u6e56\u5317\u5730\u707e/DZ_TEST/web_api_test_cases/api_test_base.py", line 162, in run_test<br/>    act_resp=ret_req.json()<br/>  File "/Users/huwei/Desktop/\u5149\u8c37\u4fe1\u606f/\u6e56\u5317\u5730\u707e/DZ_TEST/web_api_test_cases/api_test_base.py", line 216, in response_check_json<br/>    compare_dict_result(ret_exp, ret_act, diff_values)<br/>  File "/Users/huwei/Desktop/\u5149\u8c37\u4fe1\u606f/\u6e56\u5317\u5730\u707e/DZ_TEST/web_api_test_cases/api_test_base.py", line 57, in compare_dict_result<br/>    tmp_rst = compare_detail_result(exp_val, act_val)<br/>  File "/Users/huwei/Desktop/\u5149\u8c37\u4fe1\u606f/\u6e56\u5317\u5730\u707e/DZ_TEST/web_api_test_cases/api_test_base.py", line 98, in compare_detail_result<br/>    if not exp_value.startswith("##") or not exp_value.endswith("##"):<br/>AttributeError: \'int\' object has no attribute \'startswith\'<br/>',
             u'request_action => req url: \'http://192.168.3.182/zhjgdd/api/statistics/xmslTjByXzqh\'<br/><br/>payload: \'{"xzqh": "420000000000", "sjly": "3", "nf": "2025"}\'<br/><br/>exp_resp and type: \'{\'status\': 0, \'encrypted\': False, \'errmsgfilter\': True, \'result\': \'##list##>##0##\', \'desc\': u\'\\u6210\\u529f\'}\', \'<type \'dict\'>\'<br/><br/>response result : \'{"code":"401","success":"false","message":"\u6ca1\u6709\u767b\u5f55\u6216\u767b\u5f55\u5931\u6548\uff0c\u8bf7\u91cd\u65b0\u767b\u5f55","status":401}\'']]
        , 'passcontent': '无'}

    send_mail("这是一个主题", contentdic, "wei.hu@thoughtworks.com")