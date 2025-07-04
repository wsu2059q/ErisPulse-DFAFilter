from ErisPulse import sdk
import asyncio

async def main():
    try:
        # 初始化SDK
        sdk.init()
        
        # 启动适配器
        await sdk.adapter.startup()
        
        # 打印管理员列表
        admins = sdk.env.get("GroupManager.admins", [])
        print(f"管理员列表: {admins}")
        
        # 打印敏感词数量
        print(f"敏感词数量: {len(sdk.DFAFilter.list())}")
        
        # 等待用户中断
        print("程序已启动，按Ctrl+C退出...")
        while True:
            await asyncio.sleep(1)
            
    except KeyboardInterrupt:
        print("正在关闭程序...")
    except Exception as e:
        print(f"发生错误: {e}")
    finally:
        # 关闭适配器
        await sdk.adapter.shutdown()
        print("程序已关闭")

if __name__ == "__main__":
    asyncio.run(main())