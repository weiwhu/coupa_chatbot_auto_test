# coupa_chatbot测试项目


## 0、一键启动测试
sh run_test.sh test


## 1、通过 环境变量 配置 settings
export QTAF_SETTINGS_MODULE="setting.set_test"


## 2、debug命令
跑整个文件 python manage.py runtest web_api_test_cases.01Dep_Location.singleRequest

跑指定用例  python manage.py runtest web_api_test_cases.01Dep_Location.singleRequest.TestChatbotSingle/normal_data



## 3、用例级别说明：
1. priority:
   1. BVT = checklist
   2. Normal = 默认， 常规用例
2. tags：
   1. MAIN = 默认，主线

## 4、用例Demo
1. 2个 Test开头的class， 继承`WebBaseTestCase`， 基类封装在[web_api_test_cases/web_test_base.py]()
2. class中 2个属性  修改 status=> Ready, action =>ManageMarketingRisk  
3. 具体请求过程 封装在`WebBaseTestCase->run_test`中， 常规用例 只需要关注 `@datadrive.DataDrive` 数据驱动测试部分
   1. 请求数据：payload
   2. 预置结果：result， 返回json 按照字典格式复制， 中文内容加u 到""前
   3. 用例属性修改：非必填，例子 `'__attrs__': {"status": TestCase.EnumStatus.Suspend}`
4. 执行
   1. 执行方法： 见2
   2. 执行顺序：
      1. 用例执行顺序： __qtaf_seq_tests__
      2. 数据驱动执行顺序： `@datadrive.DataDrive` 从下往上
   
5. 设计和调试用例：
   1. 设计 针对接口相关参数、范围设计用例
   2. cmd执行后 在Fail用例中确认payload 和 result， 调整后 修改

## 5、参考
1、https://qta-testbase.readthedocs.io/zh/latest/environ.html

2、https://github.com/Tencent/QTAF/tree/master/testbase