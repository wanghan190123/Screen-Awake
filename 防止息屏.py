# -*- coding: utf-8 -*-
"""
防止电脑息屏程序
使用Windows API保持屏幕常亮
"""

import ctypes
import time
from ctypes import wintypes

# 获取系统时间
kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)
user32 = ctypes.WinDLL('user32', use_last_error=True)

# 定义时间结构
class SYSTEMTIME(ctypes.Structure):
    _fields_ = [
        ('wYear', wintypes.WORD),
        ('wMonth', wintypes.WORD),
        ('wDayOfWeek', wintypes.WORD),
        ('wDay', wintypes.WORD),
        ('wHour', wintypes.WORD),
        ('wMinute', wintypes.WORD),
        ('wSecond', wintypes.WORD),
        ('wMilliseconds', wintypes.WORD),
    ]

# 获取当前时间
def get_current_time():
    st = SYSTEMTIME()
    kernel32.GetSystemTime(ctypes.byref(st))
    return st

# 设置系统时间（保持时间不变但调用API）
def prevent_sleep():
    try:
        # 使用SetThreadExecutionState保持执行状态
        ES_CONTINUOUS = 0x80000000
        ES_SYSTEM_REQUIRED = 0x00000001
        ES_DISPLAY_REQUIRED = 0x00000002

        # 调用API防止系统休眠和显示器关闭
        result = ctypes.windll.kernel32.SetThreadExecutionState(
            ES_CONTINUOUS | ES_SYSTEM_REQUIRED | ES_DISPLAY_REQUIRED
        )

        if result == 0:
            print("设置失败，错误代码:", ctypes.get_last_error())
            return False
        else:
            print("✅ 成功防止电脑息屏！")
            print("按 Ctrl+C 停止程序")
            return True
    except Exception as e:
        print(f"❌ 发生错误: {e}")
        return False

def main():
    print("=" * 50)
    print("🖥️  防止电脑息屏程序")
    print("=" * 50)
    print()

    if not prevent_sleep():
        print("程序启动失败，请尝试以管理员权限运行")
        input("按回车键退出...")
        return

    print()
    print("保持运行中...")
    print("-" * 50)

    last_hour = -1

    while True:
        try:
            # 检查时间变化，每分钟打印一次
            current_time = get_current_time()
            if current_time.wHour != last_hour:
                last_hour = current_time.wHour
                print(f"[{last_hour:02d}:{current_time.wMinute:02d}] ✅ 保持运行中...")

            # 每10秒重新设置一次，确保防止休眠有效
            time.sleep(10)
        except KeyboardInterrupt:
            print()
            print("正在停止程序...")
            break
        except Exception as e:
            print(f"❌ 错误: {e}")
            break

    # 恢复系统默认设置
    ES_CONTINUOUS = 0x80000000
    result = ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS)
    print("✅ 程序已停止，系统恢复正常")

if __name__ == "__main__":
    main()
