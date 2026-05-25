import gradio as gr
from deep_translator import GoogleTranslator

# --- DATA: Languages ---
languages_dict = {
    'Auto Detect': 'auto',
    'English': 'en',
    'Hindi': 'hi',
    'Urdu': 'ur',
    'Spanish': 'es',
    'French': 'fr',
    'German': 'de',
    'Arabic': 'ar',
    'Chinese': 'zh-CN',
    'Russian': 'ru',
    'Japanese': 'ja',
    'Turkish': 'tr'
}

# Target dropdown ke liye list (Auto Detect ke bina)
target_languages = [lang for lang in languages_dict.keys() if lang != 'Auto Detect']

# --- LOGIC: Translation Function ---
def translate_process(text, source_lang, target_lang):
    if not text or not text.strip():
        return "Please enter text to see the magic... ✨"
    
    try:
        src_code = languages_dict[source_lang]
        tgt_code = languages_dict[target_lang]
        
        # API execution
        translated_text = GoogleTranslator(source=src_code, target=tgt_code).translate(text)
        return translated_text
    except Exception as e:
        return f"❌ System Error: {str(e)}"

# --- UI DESIGN: Premium Layout ---
custom_theme = gr.themes.Glass(
    primary_hue="indigo",
    secondary_hue="slate",
    font=[gr.themes.GoogleFont("Poppins"), "sans-serif"]
)

with gr.Blocks(theme=custom_theme, css=".gradio-container {max-width: 1100px !important; margin: auto;}") as demo:
    
    # 1. Header Section
    with gr.Column(elem_id="header", variant="compact"):
        gr.Markdown("""
        # <center> 🤖 CodeAlpha AI Language Translator </center>
        ### <center> Translate between 100+ languages instantly with Deep Learning API </center>
        """)

    # 2. Main Translation Workspace
    with gr.Row(variant="panel"):
        # Left Side: Input
        with gr.Column(scale=1):
            gr.Markdown("### 📥 Source")
            input_text = gr.Textbox(
                label="", 
                placeholder="Type your message here...", 
                lines=8,
                elem_id="input-box"
            )
            source_menu = gr.Dropdown(
                choices=list(languages_dict.keys()), 
                value="Auto Detect", 
                label="Detecting Language",
                interactive=True
            )

        # Right Side: Output
        with gr.Column(scale=1):
            gr.Markdown("### 📤 Translation")
            output_text = gr.Textbox(
                label="", 
                placeholder="Translation will appear here...", 
                lines=8,
                interactive=False,
                elem_id="output-box"
            )
            target_menu = gr.Dropdown(
                choices=target_languages, 
                value="Hindi", 
                label="Target Language",
                interactive=True
            )

    # 3. Action Buttons
    with gr.Row():
        submit_btn = gr.Button("🚀 Translate Now", variant="primary", size="lg")
        clear_btn = gr.Button("🧹 Clear Everything", variant="secondary", size="lg")

    # 4. Functionality Links
    submit_btn.click(
        fn=translate_process, 
        inputs=[input_text, source_menu, target_menu], 
        outputs=output_text
    )
    
    # Clear button reset logic
    clear_btn.click(
        lambda: [None, "Auto Detect", "Hindi", None], 
        outputs=[input_text, source_menu, target_menu, output_text]
    )

    gr.Markdown("<center> <br> Proudly built for CodeAlpha Internship Task 1 </center>")

# Interface Launch
demo.launch()
