"""
CursorDemo - 主程式入口
由 Cursor AI 協助開發
"""

def greet(name: str) -> str:
    """
    向使用者問好
    
    Args:
        name: 使用者名稱
    
    Returns:
        問候語字串
    """
    return f"👋 你好，{name}！歡迎來到 CursorDemo！"


def main():
    """主程式"""
    print("=" * 50)
    print("🤖 CursorDemo - AI 輔助開發示範")
    print("=" * 50)
    print()
    print(greet("開發者"))
    print()
    print("✨ Issue #1 已修復！")
    print("📝 這是由 Cursor AI 自動生成的程式碼")
    print()


if __name__ == "__main__":
    main()
