from threading import Thread
from flask import Flask, request, jsonify
import json
from llm.client import DeepSeekClient
from send_talk import send_
from db_connect import get_connection

llm = DeepSeekClient()

app = Flask(__name__)


@app.route("/flowbot/callback/phone", methods=["POST"])
def flowbot_callback():
    payload = request.get_json()

    if not payload:
        return {"code": 0}
    # print(payload)

    body = payload.get("body") or payload
    mode = payload.get("body").get('mode')
    print(f"消息类型：{mode}")

    # print("=" * 20, "接收到用户的信息")
    # print(body)
    # print("=" * 20, "接收到用户的信息")

    if mode == "init":
        on_init(body)
    elif mode == "logs":
        on_logs(body)
    elif mode == "receipt":
        on_receipt(body)
    elif mode == "callBack":
        on_callback(body)
    elif mode == "online":
        on_online(body)
    elif mode == "offline":
        on_offline(body)
    else:
        print("⚠️ 未知回调类型:", body)

    return {"code": 0}


def on_init(data):
    print("FlowBot 回调地址初始化成功:", data.get("robotId"))


def on_logs(payload):
    print("=" * 20, "接收到用户的信息")
    print(payload)
    print("=" * 20, "接收到用户的信息")

    robot_id = payload.get("robotId")
    search_text = payload.get("searchText")
    messages = payload.get("data", [])

    for msg in messages:
        role = msg.get("role")
        msg_type = msg.get("type")
        content = msg.get("data", {})

        # 只关心用户消息
        if role != "user":
            continue

        handle_user_message(
            robot_id=robot_id,
            search_text=search_text,
            msg_type=msg_type,
            content=content
        )


def handle_user_message(robot_id, search_text, msg_type, content):
    """
    处理用户信息并返回信息
    :param robot_id:
    :param search_text: 消息来源｛个人，群聊｝
    :param msg_type:
    :param content:
    :return:
    """
    group_nick_name = content.get('groupNickname')
    if msg_type == "text":
        text = content.get("message")
        print(f"[文本] 来源：{search_text}-{group_nick_name}: {text}")
        answer = llm.chat(
            text,
            system_prompt="你是一个企业微信机器人，回答要简短、专业"
        )
        print(f"[模型回答] {answer}")
        send_(answer, search_text)



    elif msg_type == "image":
        print(f"[图片] 来自 {search_text}-{group_nick_name}")

    elif msg_type == "voice":
        print(f"[语音] {search_text}-{group_nick_name} 内容:", content.get("message"))


def on_receipt(payload):
    data = payload.get("data", {})
    task_id = data.get("taskId")
    task_count = data.get("taskCount")

    print(f"[Receipt] taskId={task_id}, 队列剩余={task_count}")


def on_callback(payload):
    print("=" * 30, "callback - start")
    print(payload)
    data = payload.get("data", {})
    task_id = data.get("taskId")
    status = data.get("status")
    response = data.get("response")

    print(f"[Callback] taskId={task_id}, status={status}")

    if status == "success":
        handle_task_success(task_id, response)
    print("=" * 30, "callback - end")


def handle_task_success(task_id, response):
    # print(response)
    pass


def on_online(payload):
    print("机器人上线:", payload.get("robotId"))


def on_offline(payload):
    print("机器人离线:", payload.get("robotId"))

def get_history_info():
    """
    查询群组历史信息
    :return:
    """
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute('SELECT content from wechat_session_archive where roomid="wrymMtDQAAX5ZgiWn6o0_RJjPRBYJ3yA"')
            return cursor.fetchall()

if __name__ == "__main__":
    app.run(port=5001, threaded=True)
