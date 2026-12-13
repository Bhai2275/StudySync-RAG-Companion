def handle_chat(message, chat_history):
    if not message or not message.strip():
        return "", chat_history, None
    chat_history = chat_history or []
    try:
        bot_reply, generated_pdf = ask_studysync(message)
    except Exception as e:
        bot_reply = f"❌ **Error:** {str(e)}"
        generated_pdf = None

    chat_history.append({"role": "user", "content": message})
    chat_history.append({"role": "assistant", "content": bot_reply})
    return "", chat_history, generated_pdf


with gr.Blocks(title="StudySync - Academic RAG Companion") as demo:
    gr.Markdown(
        """
# 📚 StudySync: An Academic Companion Utilizing RAG
Upload your PDF, PPTX, or DOCX study materials and chat in English, Hinglish, Urdu, or Hindi, generate 100 MCQs, Subjective Q&A, Comparison Tables, or export Translated PDF Notes.
"""
    )
    with gr.Row():
        with gr.Column(scale=1):
            gr.Markdown("### 1. Upload Study Material")
            file_input = gr.File(
                label="Upload Lecture Slides / Docs (PDF, PPTX, DOCX)",
                file_count="multiple",
                file_types=[".pdf", ".pptx", ".docx"],
            )
            process_btn = gr.Button("🚀 Process & Index Files", variant="primary")
            status_box = gr.Textbox(label="Database Status", interactive=False, lines=2)
            gr.Markdown("### 2. Download Generated PDF")
            pdf_output = gr.File(label="Download Notes / 100 MCQs PDF")
            gr.Markdown(
                """
💡 **Try These Prompts:**
* Explain the main topic in Hinglish
* Mujhe is chapter ke notes Urdu mein PDF bana kar do
* Generate 100 MCQs on [Topic Name]
* Give 5 short questions and 2 long questions for exam
* What is the difference between [Concept A] and [Concept B]?
"""
            )
        with gr.Column(scale=2):
            gr.Markdown("### 3. Ask StudySync (Any Language)")
            chatbot = gr.Chatbot(height=500, label="StudySync Assistant", type="messages")
            with gr.Row():
                msg_input = gr.Textbox(
                    placeholder="Apna sawal likhein (English, Hinglish, Urdu, ya Hindi mein)...",
                    show_label=False,
                    scale=4,
                )
                send_btn = gr.Button("Send 📤", variant="primary", scale=1)
            clear_btn = gr.Button("🗑️ Clear Chat")

    process_btn.click(fn=process_uploaded_files, inputs=[file_input], outputs=[status_box])
    msg_input.submit(fn=handle_chat, inputs=[msg_input, chatbot], outputs=[msg_input, chatbot, pdf_output])
    send_btn.click(fn=handle_chat, inputs=[msg_input, chatbot], outputs=[msg_input, chatbot, pdf_output])
    clear_btn.click(lambda: ([], None), outputs=[chatbot, pdf_output])

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 7860)),
    )
