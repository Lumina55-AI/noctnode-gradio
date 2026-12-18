"""Edit this example to try your own Python function in the browser."""

import gradio as gr


def summarize(text):
    return len(text), len(text.splitlines())


if __name__ == "__main__":
    gr.Interface(
        fn=summarize,
        inputs=gr.Textbox(lines=6, label="Text"),
        outputs=[gr.Number(label="Characters"), gr.Number(label="Lines")],
        title="Text counter",
        examples=[["Hello, NoctNode!"], ["one\ntwo"]],
        analytics_enabled=False,
    ).launch(server_name="127.0.0.1", server_port=7860, share=False)
