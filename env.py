from ErisPulse import sdk
# 设置GroupManager管理员列表
sdk.env.set("GroupManager.global_admins", [
    "5197892"
])

# 设置云湖适配器配置
sdk.env.set("YunhuAdapter", {
    "token": "",       # 请填写机器人Token
    "mode": "server",  # server / polling
    "server": {
        "host": "0.0.0.0",
        "port": 25888,
        "path": "/yunhu/webhook"
    }
})