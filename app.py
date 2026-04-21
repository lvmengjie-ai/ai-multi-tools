import gradio as gr
from langchain_community.chat_models import ChatTongyi

def ai_tool(input_text, task_type):
    llm = ChatTongyi(
        model_name="qwen-turbo",
        dashscope_api_key="sk-"
    )
    if task_type == "总结":
        prompt = f"请帮我总结这段文字：{input_text}"
    elif task_type == "润色":
        prompt = f"请帮我润色文案：{input_text}"
    elif task_type == "问答":
        prompt = f"请回答：{input_text}"
    else:
        prompt = input_text
    res = llm.invoke(prompt)
    return res.content

with gr.Blocks(title="AI多功能工具站") as demo:
    gr.Markdown("# AI多功能工具站（总结/润色/问答）")
    input_text = gr.Textbox(label="输入内容")
    task_type = gr.Dropdown(["总结", "润色", "问答"], label="功能选择")
    output = gr.Textbox(label="输出结果")
    btn = gr.Button("运行")
    btn.click(ai_tool, inputs=[input_text, task_type], outputs=output)

if __name__ == "__main__":
    demo.launch()
