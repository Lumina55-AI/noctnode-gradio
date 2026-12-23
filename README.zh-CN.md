<p align="center">
  <img src="./icon.svg" alt="Gradio" width="64" height="64">
</p>

<h1 align="center">NoctNode Gradio</h1>

<p align="center">把 Python 函数变成可以在浏览器操作的小应用。从自带的文本统计示例开始，换成自己的处理逻辑。</p>

| 环境 | 说明 |
| --- | --- |
| 镜像版本 | `6.34.0-py312-r3` |
| 运行平台 | Ubuntu 24.04 · x86-64 · CPU |
| 运行时 | Python 3.12 · Gradio 6.34.0（`/opt/gradio`） |
| 示例文件 | `/opt/gradio/demo.py` |
| 常用工具 | Git、`curl`、`wget`、Vim、nano、`tmux`、`jq`、`htop`、`unzip` |

该模板运行在 CPU 上，不含模型权重或 GPU 推理框架。

创建实例时选择 **CPU** 套餐，在「预装环境与应用」中选择 **Gradio**，核对上表中的版本。实例运行后，打开网页终端或通过 SSH 登录。

## 运行示例副本

示例在 CPU 上本地运行，无需下载模型或提供密钥。

```bash
cd /home/work
cp -n /opt/gradio/demo.py demo.py
/opt/gradio/bin/python /home/work/demo.py
```

## 在自己的电脑上打开页面

保持服务运行。在**自己电脑**上另开终端，复制实例详情里的 SSH 命令，在 `ssh` 后插入 `-N -L 127.0.0.1:7860:127.0.0.1:7860`，保留原来的登录名、地址和 SSH 端口。执行后不要关闭这个终端，在浏览器访问 `127.0.0.1:7860`。

输入 `Hello`，点击 **Submit**，结果应为 **5** 个字符、**1** 行。另起一行输入内容后再次提交，观察结果变化。

## 修改应用

按 **Ctrl+C** 停止服务。用 `nano` 或 `vim` 编辑 `/home/work/demo.py`，把 `summarize` 改成下面的函数，再执行 `/opt/gradio/bin/python /home/work/demo.py` 重启，统计时就会忽略空格。

```python
def summarize(text):
    return len(text.replace(" ", "")), len(text.splitlines())
```

## 常见问题

**需要为应用安装额外 Python 依赖？** 在 `/home/work` 下的项目目录创建虚拟环境（`python -m venv .venv && source .venv/bin/activate`），再用 `python -m pip install` 安装 `gradio` 及所需依赖。

**提示端口被占用？** 先停止上一个示例再启动。示例默认关闭公开分享，只需将 `7860` 端口通过 SSH 转发到自己的电脑。

> 请将文件保存在 `/home/work`，销毁实例前先备份到实例外。关闭终端后，运行中的实例仍会计费。
