import json
import urllib.parse

import requests
from urllib.parse import urljoin,urlencode

base_url = 'https://api.flowbot.xlrpa.com'

payload = {
    # 'robotId':'246ebd1ba55994bcdcd95224fb9a003e',
    'robotId': 'b431e87bcf3bda6b16285cec9c7f6eda'
}

# 回调接口
call_back_url = urljoin(base_url, f'/api/updateCallBackUrl?{urlencode(payload)}')

# 发送任务接口
send_task_url = urljoin(base_url, f'/api/sendTask?{urlencode(payload)}')

# 获取机器人信息
get_robot_info_url = urljoin(base_url, f'/api/getRobotInfo?{urlencode(payload)}')

headers = {
    'Content-Type': 'application/json'
}

task_data = {
    "taskList":[
        {
            "type": 50001,
            "groupName":"测试002",
            "groupUsers":["花卷.","阿梦3019"],
            "groupNotice":"这是群公告,自动创建002，在测试群002内显示"
        }
    ]
}

stop_bot = {
    "taskList":[
        {
            "type":"START_SCRIPT"
        }
    ]
}


call_back_data = {
    # 线上机器人回调
    # "callBackUrl":  "https://n8n.aiorange.com/webhook/flowbot/callback"
    # 手机机器人回调
    "callBackUrl":  "https://n8n.aiorange.com/webhook/flowbot/callback/phone"
}

# 执行指令
resp = requests.post(url = send_task_url, headers = headers, data=json.dumps(task_data))
print(resp.json())
# 绑定回调地址
# call_resp = requests.post(url=call_back_url, headers=headers, data=json.dumps(call_back_data))
# print(call_resp.json())
#
# # 获取机器人信息
# rebot_info = requests.post(url = get_robot_info_url, headers = headers)
# print(rebot_info.json())

