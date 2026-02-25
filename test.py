# ErisPulse 主程序文件
# 本文件由 SDK 自动创建，您可随意修改
import asyncio
from ErisPulse import sdk

def dfa_test(dfa):
    # 测试文本
    text = "你好，我是ErisPulse; 而你,我的朋友, 你是傻逼"
    sdk.logger.info(f"测试文本: {text}\n")
    sdk.logger.info(f"词库: {dfa.list()}\n")

    # 1. 检查敏感词
    has_sensitive = dfa.check(text)
    sdk.logger.info(f"敏感词检测结果: {has_sensitive}\n")
    
    # 2. 过滤文本
    filtered_text = dfa.filter(text)
    sdk.logger.info(f"过滤后文本: {filtered_text}\n")
    
    # 3. 添加新敏感词
    new_word = "ErisPulse"
    add_result = dfa.add(new_word)
    sdk.logger.info(f"添加敏感词'{new_word}': {add_result}\n")
    
    # 4. 检查新添加的敏感词
    check_new = dfa.check("这个文本包含ErisPulse")
    sdk.logger.info(f"检测新敏感词: {check_new}\n")
    
    # 5. 列出所有敏感词
    word_list = dfa.list()
    sdk.logger.info(f"当前敏感词列表: {word_list}\n")
    
    # 6. 删除敏感词
    remove_result = dfa.remove("ErisPulse")
    sdk.logger.info(f"删除敏感词'ErisPulse': {remove_result}\n")
    
    # 7. 检查删除后的效果
    check_removed = dfa.check("你是ErisPulse")
    sdk.logger.info(f"检测已删除的敏感词: {check_removed}\n")
    
    # 8. 批量更新词库
    sdk.logger.info(f"词库: {dfa.list()}\n")
    new_words = "苹果\n香蕉\n橘子"
    update_result = dfa.update(new_words)
    sdk.logger.info(f"批量更新词库: {update_result}")
    sdk.logger.info(f"更新后词库: {dfa.list()}\n")

async def main():
    try:
        await sdk.init()
        await sdk.adapter.startup()
        sdk.env.set("DFAFilter.words", "傻逼")

        # 初始化DFA过滤器
        dfa = sdk.DFAFilter
        
        sdk.logger.info("测试开始")
        dfa_test(dfa)

        # 保持程序运行(不建议修改)
        await asyncio.Event().wait()
    except Exception as e:
        sdk.logger.error(e)
    except KeyboardInterrupt:
        sdk.logger.info("正在停止程序")
    finally:
        await sdk.adapter.shutdown()

if __name__ == "__main__":
    asyncio.run(main())
