<p align="center">
  <img src="./icon.svg" alt="Gradio" width="64" height="64">
</p>

<h1 align="center">NoctNode Gradio</h1>

<p align="center">Turn a Python function into an interactive web demo on CPU, starting from the bundled text counter.</p>

| Environment | Details |
| --- | --- |
| Version | `6.34.0-py312-r3` |
| Platform | Ubuntu 24.04 · x86-64 · CPU |
| Runtime | Python 3.12 · Gradio 6.34.0 (`/opt/gradio`) |
| Demo file | `/opt/gradio/demo.py` |
| Utilities | Git, `curl`, `wget`, Vim, nano, `tmux`, `jq`, `htop`, `unzip` |

This template runs on CPU and does not include model weights or GPU frameworks.

Choose a **CPU** plan. Under **Preinstalled environment**, select **Gradio** and check the version shown above. Once the instance is running, open the web terminal or connect over SSH.

## Run an editable copy of the demo

The example runs locally on CPU with no downloads or API keys.

```bash
cd /home/work
cp -n /opt/gradio/demo.py demo.py
/opt/gradio/bin/python /home/work/demo.py
```

## Open the app on your computer

Keep the server running. Open a new terminal on **your own computer**, copy the instance's SSH command, insert `-N -L 127.0.0.1:7860:127.0.0.1:7860` right after `ssh`, and keep the login user, host, and port unchanged. Leave that terminal open and open `127.0.0.1:7860` in your browser.

Type `Hello` and click **Submit**. Expect **5** characters and **1** line. Add a second line and submit again to verify updates.

## Edit the logic

Press **Ctrl+C** to stop the app, edit `/home/work/demo.py` with `nano` or `vim`, and replace `summarize` with the version below so spaces are ignored. Restart with `/opt/gradio/bin/python /home/work/demo.py`.

```python
def summarize(text):
    return len(text.replace(" ", "")), len(text.splitlines())
```

## Troubleshooting

**Need additional Python dependencies?** Create a virtual environment in your project folder under `/home/work` (`python -m venv .venv && source .venv/bin/activate`) and install packages including `gradio` with `python -m pip install`.

**Port already in use?** Stop the previous demo process first. Public share links stay disabled by default; forward port `7860` over SSH instead.

> Save your work in `/home/work` and back it up outside the instance before destroying it. Closing the terminal leaves the instance running and billable.
