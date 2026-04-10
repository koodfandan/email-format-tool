# 邮箱格式转换工具

一款批量邮箱数据格式转换工具，支持 49+ 预置格式模板，可自定义模板。

## 功能

- **49+ 预置模板**：覆盖基础格式、Graph API、IMAP、POP3、SMTP、Token/Cookie、Proxy、个人信息等 12 个分类
- **自定义模板**：用 `{字段名}` 定义任意格式，支持保存和管理
- **批量转换**：一键批量转换，支持去重和去空行
- **快捷操作**：Ctrl+Enter 转换、Ctrl+Shift+C 复制、剪贴板粘贴
- **现代 UI**：基于 customtkinter 的圆角暗色主题界面

## 使用方法

### 直接运行 exe（推荐）

从 [Releases](https://github.com/koodfandan/email-format-tool/releases) 下载 `EmailFormatTool.exe`，双击运行。无需安装 Python。

### 从源码运行

```bash
pip install customtkinter
python main.py
```

## 格式示例

| 分类 | 模板示例 |
|------|---------|
| 基础格式 | `{email}:{password}` |
| Graph API | `{email}:{password}:{client_id}:{refresh_token}` |
| IMAP | `{email}:{password}:{imap_host}:{imap_port}` |
| Token | `{email}:{password}:{token}:{cookie}` |
| Proxy | `{email}:{password}:{proxy_host}:{proxy_port}` |

## 转换示例

```
输入格式: {email}:{password}:{token}
输出格式: {email}----{password}

输入数据:
user1@gmail.com:pass123:abc_token
user2@outlook.com:pass456:def_token

输出结果:
user1@gmail.com----pass123
user2@outlook.com----pass456
```

## 技术栈

- Python 3.12
- customtkinter (现代 UI)
- PyInstaller (打包 exe)

## License

MIT
