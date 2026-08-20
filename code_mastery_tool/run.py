#!/usr/bin/env python3
"""
Code Mastery Tool - Local Server Launcher
启动本地服务器以运行 Code Mastery 学习工具
"""

import http.server
import socketserver
import webbrowser
import os
import sys

PORT = 8000
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

def main():
    os.chdir(DIRECTORY)
    
    # 查找可用端口
    port = PORT
    handler = http.server.SimpleHTTPRequestHandler
    
    print("\n" + "="*60)
    print("🎮 Code Mastery Tool - Python & C++ 学习之旅")
    print("="*60)
    print(f"\n📂 项目目录：{DIRECTORY}")
    print(f"\033[94m🌐 访问地址：http://localhost:{port}/index.html\033[0m")
    print("\n✨ 功能特性:")
    print("   • 线稿米白视觉风格")
    print("   • 流畅的动画特效")
    print("   • Python 基础与爬虫学习")
    print("   • C++ 基础与游戏开发")
    print("   • 交互式问答系统")
    print("   • 剧情驱动的学习体验")
    print("\n按 Ctrl+C 停止服务器")
    print("="*60 + "\n")
    
    # 自动打开浏览器
    try:
        webbrowser.open(f"http://localhost:{port}/index.html")
    except:
        pass
    
    # 启动服务器
    try:
        with socketserver.TCPServer(("", port), handler) as httpd:
            print(f"✅ 服务器已在端口 {port} 启动")
            httpd.serve_forever()
    except OSError as e:
        print(f"❌ 错误：端口 {port} 已被占用")
        print(f"   请尝试使用其他端口或关闭占用该端口的程序")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n👋 服务器已停止")
        sys.exit(0)

if __name__ == "__main__":
    main()
