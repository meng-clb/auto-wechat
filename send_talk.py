import json
import urllib.parse

import requests
from urllib.parse import urljoin, urlencode

base_url = 'https://api.flowbot.xlrpa.com'

payload = {
    # 'robotId':'246ebd1ba55994bcdcd95224fb9a003e'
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


def send_(content, users):
    """

    :param content: 接收到的消息
    :param users: 消息来源
    :return:
    """
    task_data = {
        "taskList": [
            {
                "type": 10001,
                "searchText": f"{users}",
                "message": f"{content}"
            }
        ]
    }
    # 执行指令
    resp = requests.post(url=send_task_url, headers=headers, data=json.dumps(task_data))
    print("=" * 20, "执行发送")
    print(resp.json())
    print("=" * 20, "执行发送结束")
