# 推文内容抓取工具 / Tweet Content Fetcher

一个简单易用的 Twitter/X 推文内容抓取工具，支持图形界面和命令行两种使用方式。

## ✨ 特性

- 🎯 **简单易用** - 粘贴链接，一键抓取
- 📺 **支持视频** - 自动获取多种分辨率的视频下载链接
- 🖼️ **支持图片** - 获取高清图片下载链接
- 📊 **完整信息** - 显示推文内容、作者信息、互动数据
- 💾 **灵活保存** - 支持 JSON 和 Markdown 两种格式
- 🖥️ **图形界面** - 友好的中文界面，无需编程基础
- 🚀 **单文件运行** - 可打包成 EXE，无需安装 Python

## 📦 快速开始

### 方式一：使用图形界面（推荐）

1. **直接运行 Python 脚本**
   ```bash
   python tweet_fetcher_gui.py
   ```

2. **或打包成 EXE 后使用**
   ```bash
   build_exe.bat
   # 然后双击 dist/推文抓取工具.exe
   ```

### 方式二：命令行版本

```bash
python fetch_tweet.py https://x.com/用户名/status/推文ID
```

## 🎯 使用示例

### 图形界面使用

1. 打开程序
2. 粘贴推文链接：`https://x.com/linnuoyan2/status/2017214214801375365`
3. 点击"抓取"按钮
4. 查看视频/图片下载链接
5. 点击"保存"按钮保存结果

### 命令行使用

```bash
# 使用完整链接
python fetch_tweet.py https://x.com/user/status/123456

# 使用推文ID
python fetch_tweet.py 123456
```

## 📁 文件说明

- `tweet_fetcher_gui.py` - 图形界面版本（推荐）
- `fetch_tweet.py` - 命令行版本
- `build_exe.bat` - 打包成 EXE 的批处理脚本
- `使用说明.md` - 详细使用说明
- `README.md` - 本文件

## 🔧 打包成 EXE

### 方法一：使用批处理脚本（简单）

```bash
build_exe.bat
```

### 方法二：手动打包

```bash
# 安装 PyInstaller
pip install pyinstaller

# 打包
pyinstaller --onefile --windowed --name "推文抓取工具" tweet_fetcher_gui.py
```

打包完成后，EXE 文件位于 `dist` 文件夹中。

## 📋 系统要求

- **Python 版本**：3.6 或更高
- **操作系统**：Windows、macOS、Linux
- **依赖库**：仅使用 Python 内置库（tkinter、urllib、ssl、json）

打包成 EXE 后：
- **操作系统**：Windows 7 或更高
- **无需安装 Python**

## 📝 输出文件

每次抓取会生成：
- `tweet_推文ID.json` - 完整的原始 JSON 数据
- `tweet_推文ID.md` - 格式化的 Markdown 文件

## 🛠️ 常见问题

**Q: 抓取失败怎么办？**
- 检查链接是否正确
- 确保网络连接正常

**Q: 视频无法下载？**
- 复制蓝色链接到浏览器地址栏
- 或使用下载工具（如 IDM、迅雷）

**Q: EXE 被杀毒软件拦截？**
- 这是误报，添加到信任列表即可

更多问题请查看 [使用说明.md](使用说明.md)

## 📄 许可证

本工具仅供学习和个人使用。

## 🙏 致谢

- [FxTwitter API](https://github.com/FixTweet/FxTwitter) - 提供推文数据接口
- [PyInstaller](https://www.pyinstaller.org/) - Python 打包工具