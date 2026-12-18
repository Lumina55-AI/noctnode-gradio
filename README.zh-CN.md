<p align="center">
  <img src="./icon.svg" alt="Gradio" width="64" height="64">
</p>

<h1 align="center">NoctNode Gradio</h1>

<p align="center">把 Python 函数变成可以在浏览器操作的小应用。从自带的文本统计示例开始，换成自己的处理逻辑。</p>

| 环境 | 说明 |
| --- | --- |
| 镜像版本 | `6.34.0-py312-r1` |
| 运行平台 | Ubuntu 24.04 · x86-64 · CPU |
| 开发环境 | Python 3.12 · Gradio 6.34.0 |
| 示例文件 | `/opt/gradio/demo.py` |

创建实例时选择 **CPU** 套餐，在「预装环境与应用」中选择 **Gradio**，核对上表中的版本。实例运行后，打开网页终端或通过 SSH 登录。

## 运行示例副本

示例在 CPU 上本地运行，无需下载模型或提供密钥。首次运行以下命令，在数据盘创建副本。

```bash
cd /home/work
source /opt/gradio/bin/activate
cp -n /opt/gradio/demo.py demo.py
python demo.py
```

## 在自己的电脑上打开页面

保持服务运行。在**自己电脑**上另开终端，复制实例详情里的 SSH 命令，在 `ssh` 后插入 `-N -L 127.0.0.1:7860:127.0.0.1:7860`，保留原来的登录名、地址和 SSH 端口。执行后不要关闭这个终端，在浏览器访问 `127.0.0.1:7860`。

输入 `Hello`，点击 **Submit**，结果应为 **5** 个字符、**1** 行。另起一行输入内容后再次提交，观察结果变化。

## 修改应用

按 **Ctrl+C** 停止服务。编辑 `/home/work/demo.py`，把 `summarize` 改成下面的函数，在同一终端重新运行 `python demo.py`，统计时就会忽略空格。

```python
def summarize(text):
    return len(text.replace(" ", "")), len(text.splitlines())
```

## 常见问题

**重新登录后提示找不到 Gradio？** 运行 `/opt/gradio/bin/python /home/work/demo.py`。

**提示端口被占用？** 先停止上一个示例再启动。示例默认关闭公开分享，只需将端口转发到自己的电脑。

> 请将文件保存在 `/home/work`，销毁实例前先备份到实例外。关闭终端后，运行中的实例仍会计费。
