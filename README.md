# 局域网即时通信系统

基于 Python Socket 和 Tkinter 的课程设计，采用客户端与服务端架构。服务端为每条接入连接分配处理线程，通过 TCP 转发群聊、私聊、文件和视频帧。

## 功能

- 群聊、私聊、在线用户列表和上下线通知。
- 群聊和私聊文件传输，单文件最大 10 MiB。
- 一对一视频邀请与多人视频会议，使用 OpenCV 采集和压缩画面。
- 服务端日志、系统广播和在线用户管理。

## 本机体验

使用带 Tkinter 的 Python 3.10 或以上版本。Windows 上可用 `python -m tkinter` 检查 Tkinter 是否可用。在项目根目录运行以下命令。

```sh
python -m pip install -r requirements.txt
python start.py
```

1. 启动器会打开一个服务端窗口和两个客户端窗口。在服务端菜单选择「服务器 → 启动服务器」，端口使用默认的 `8888`。
2. 在两个客户端分别选择「连接 → 连接到服务器」，填写不同且不含空格的用户名，地址用 `127.0.0.1`，端口用 `8888`。
3. 群聊可直接发消息，私聊可从在线用户名单里选择对方。接收的文件保存在 `received_files/`。

也可以分别运行 `python gui_server.py` 和 `python gui_client.py`。只想测试文本群聊时，另有不依赖第三方库的命令行版。在不同终端运行 `python server.py` 和 `python client.py`。

## 局域网与视频

默认服务端只监听本机。在可信局域网内演示时，用以下任一方法把绑定地址设置为服务端电脑的局域网 IPv4 地址，再启动服务端。下例的地址需替换成实际值。

```powershell
$env:CHATROOM_BIND = "192.168.1.10"
python gui_server.py
```

```sh
CHATROOM_BIND=192.168.1.10 python gui_server.py
```

客户端填写同一局域网地址和端口。视频演示建议使用各自有摄像头的设备，避免多个客户端争用同一个摄像头。此版本传输视频画面，音频未实现。一对一保留实验性 UDP 路径，当前可用的帧转发流程走 TCP。多人视频同样经 TCP 转发。

这是本机或可信局域网课程演示，使用明文 TCP 和用户昵称。同一服务器上的多人视频转发依赖客户端按房间筛选。

## 实现

TCP 消息由 4 字节大端长度头和 UTF-8 消息体组成。接收端按长度循环读取，区分连续消息和分段到达的数据。文件和 JPEG 视频帧使用 Base64 编入消息体。服务端按用户连接广播或定向转发。

| 文件 | 作用 |
| --- | --- |
| `gui_server.py`、`gui_client.py` | 图形界面与多用户通信 |
| `server.py`、`client.py` | 命令行文本群聊演示 |
| `start.py` | 启动一个图形服务端和两个客户端 |
| `requirements.txt` | 图形客户端依赖 |
| [一对一视频检查](PRIVATE_VIDEO_CALL_TEST_GUIDE.md)、[多人视频检查](MULTI_VIDEO_TEST_GUIDE.md) | 手动演示步骤 |

## 项目来源

本仓库是课程项目的公开演示版，基于 [原聊天室项目](https://github.com/UrlAo/chatroom/tree/000) 的本地版本整理。
