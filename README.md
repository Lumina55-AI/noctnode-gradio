<p align="center">
  <img src="./icon.svg" alt="Gradio" width="64" height="64">
</p>

<h1 align="center">NoctNode Gradio</h1>

<p align="center">Turn a Python function into a private web app. Start with a working text counter and adapt it to your own inputs.</p>

| Environment | Details |
| --- | --- |
| Version | `6.34.0-py312-r1` |
| Platform | Ubuntu 24.04 · x86-64 · CPU |
| Tools | Python 3.12 · Gradio 6.34.0 |
| Example | `/opt/gradio/demo.py` |

Choose a **CPU** plan. Under **Preinstalled environment**, select **Gradio** and check the version above. Open the web terminal or connect over SSH when the instance is running.

## Run your own copy of the example

The demo runs locally on CPU. No model, download or API key is needed. Run these commands once to make a working copy.

```bash
cd /home/work
source /opt/gradio/bin/activate
cp -n /opt/gradio/demo.py demo.py
python demo.py
```

## Open the app on your computer

Keep the service running. In a separate **local** terminal, copy the SSH command from the instance details and insert `-N -L 127.0.0.1:7860:127.0.0.1:7860` immediately after `ssh`. Keep the original login, host and SSH port. Leave that terminal open and visit `127.0.0.1:7860` in your browser.

Enter `Hello` and click **Submit**. The results are **5** characters and **1** line. Try adding a new line and submitting again.

## Adapt the app

Stop the service with **Ctrl+C**. Edit `/home/work/demo.py` and replace `summarize` with the following function to exclude spaces from the count. Run `python demo.py` again in the same terminal.

```python
def summarize(text):
    return len(text.replace(" ", "")), len(text.splitlines())
```

## Troubleshooting

**Missing Gradio after reconnecting?** Run `/opt/gradio/bin/python /home/work/demo.py`.

**Port already in use?** Stop the earlier copy before restarting. The example keeps public sharing off. Only forward the port to your own computer.

> Keep your files in `/home/work` and back them up outside the instance before destroying it. Closing a terminal does not stop billing for a running instance.
