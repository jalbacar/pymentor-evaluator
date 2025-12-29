"""
Python Code Quality Evaluator - Streamlit Web App
Multi-provider AI support: OpenAI, Google Gemini, OpenRouter
"""

import streamlit as st
import os
from datetime import datetime
from src.core.evaluator import evaluate_code

st.set_page_config(
    page_title="Python Code Quality Evaluator",
    page_icon="🐍",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 1rem;
    }
    .sub-header {
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .cost-info {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-header">🐍 Python Code Quality Evaluator</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">AI-powered code review with certification level support</div>', unsafe_allow_html=True)

with st.sidebar:
    st.header("⚙️ Configuration")
    
    ai_provider = st.selectbox(
        "AI Provider",
        ["OpenAI", "OpenRouter"],
        help="Select your AI provider (Gemini temporarily disabled due to compatibility issues)",
        key="ai_provider_select"
    )
    
    st.warning("⚠️ Google Gemini is temporarily disabled due to CrewAI compatibility issues. Please use OpenAI or OpenRouter.")
    
    api_key = None
    if ai_provider == "OpenAI":
        st.info("💡 Get your API key at: https://platform.openai.com/api-keys")
        api_key = st.text_input("OpenAI API Key", type="password", help="Your OpenAI API key (starts with 'sk-...')", key="openai_key")
        if api_key:
            os.environ['OPENAI_API_KEY'] = api_key
            os.environ['AI_PROVIDER'] = 'openai'
        model_info = "**Cost:** ~$0.01-$0.05/evaluation\n\n**Model:** GPT-3.5-turbo\n\n✅ **Fully tested and working**"
        
    else:  # OpenRouter
        st.info("💡 Get your API key at: https://openrouter.ai/keys")
        api_key = st.text_input("OpenRouter API Key", type="password", help="Your OpenRouter API key", key="openrouter_key")
        if api_key:
            os.environ['OPENROUTER_API_KEY'] = api_key
            os.environ['AI_PROVIDER'] = 'openrouter'
        model_info = "**Cost:** Varies by model\n\n**Models:** GPT, Claude, Llama, etc.\n\n**Advantage:** Choose cheapest available!"
    
    st.markdown(f'<div class="cost-info">{model_info}</div>', unsafe_allow_html=True)
    
    st.divider()
    
    st.subheader("📚 Certification Level")
    cert_level = st.selectbox("Select Level", ["PCEP", "PCAP", "PCPP"], index=1, key="cert_level_select")
    
    level_descriptions = {
        "PCEP": "🟢 **Entry-Level** - Basic Python concepts",
        "PCAP": "🟡 **Associate** - Intermediate Python with OOP",
        "PCPP": "🔴 **Professional** - Advanced Python with optimization"
    }
    st.markdown(level_descriptions[cert_level])
    
    st.divider()
    st.subheader("🤖 Active Agents")
    
    agents_by_level = {
        "PCEP": ["Code Quality", "Documentation", "Recommendations"],
        "PCAP": ["Code Quality", "Security", "Documentation", "Recommendations"],
        "PCPP": ["Code Quality", "Security", "Performance", "Documentation", "Recommendations"]
    }
    
    for agent in agents_by_level[cert_level]:
        st.markdown(f"✅ {agent}")
    
    st.divider()
    st.subheader("🌍 Output Language")
    output_lang = st.selectbox(
        "Language",
        ["en", "es", "ca", "gl", "eu"],
        index=0,
        format_func=lambda x: {
            "en": "🇬🇧 English",
            "es": "🇪🇸 Español",
            "ca": "🇪🇸 Català",
            "gl": "🇪🇸 Galego",
            "eu": "🇪🇸 Euskara"
        }[x],
        key="output_lang_select"
    )

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📝 Your Python Code")
    
    input_method = st.radio("Input method", ["Paste code", "Upload file"], horizontal=True)
    
    code = ""
    if input_method == "Paste code":
        # Initialize session state for code if not exists
        if 'code_input' not in st.session_state:
            st.session_state.code_input = ""
        
        # Clear button
        col_input, col_clear = st.columns([5, 1])
        with col_clear:
            if st.button("🗑️ Clear", help="Clear code input", use_container_width=True):
                st.session_state.code_input = ""
                st.rerun()
        
        code = st.text_area(
            "Paste your Python code here",
            value=st.session_state.code_input,
            height=400,
            placeholder="def my_function():\n    # Your code here\n    pass",
            key="code_area"
        )
        st.session_state.code_input = code
    else:
        uploaded_file = st.file_uploader("Upload Python file", type=['py'])
        if uploaded_file:
            code = uploaded_file.read().decode('utf-8')
            st.code(code, language='python')

with col2:
    st.subheader("📊 Evaluation Results")
    
    if st.button("🚀 Evaluate Code", type="primary", use_container_width=True):
        if not api_key:
            st.error(f"⚠️ Please provide your {ai_provider} API key in the sidebar")
        elif not code:
            st.error("⚠️ Please provide some code to evaluate")
        else:
            with st.spinner(f"🤖 Evaluating with {ai_provider}... This may take 30-60 seconds"):
                try:
                    # Debug: Show selected parameters
                    st.info(f"🔍 Evaluating with: Level={cert_level}, Language={output_lang}")
                    
                    results = evaluate_code(code, "python", output_lang, cert_level)
                    
                    st.success("✅ Evaluation completed!")
                    
                    score = results.get('score', 0)
                    st.metric("Quality Score", f"{score}/100")
                    
                    st.subheader("📋 Summary")
                    st.info(results.get('summary', 'No summary available'))
                    
                    st.subheader("💡 Recommendations")
                    recommendations = results.get('recommendations', [])
                    if recommendations:
                        for i, rec in enumerate(recommendations, 1):
                            if isinstance(rec, str) and '[' in rec:
                                priority = rec.split(']')[0].replace('[', '')
                                content = rec.split(']', 1)[1].strip()
                                
                                priority_emoji = {
                                    'CRITICAL': '🔴',
                                    'HIGH': '🟠',
                                    'MEDIUM': '🟡',
                                    'LOW': '🟢'
                                }.get(priority, '⚪')
                                
                                st.markdown(f"{priority_emoji} **{i}.** {content}")
                            else:
                                st.markdown(f"• {rec}")
                    else:
                        st.write("No recommendations")
                    
                    critical_issues = results.get('critical_issues', [])
                    if critical_issues:
                        st.subheader("⚠️ Critical Issues")
                        for issue in critical_issues:
                            st.error(issue)
                    
                    with st.expander("📄 Detailed Report"):
                        st.text(results.get('detailed_report', 'No detailed report available'))
                    
                    if 'recommendations_examples' in results:
                        st.subheader("📥 Download Recommendations File")
                        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                        filename = f"recomendaciones_{timestamp}.py"
                        
                        st.download_button(
                            label="⬇️ Download Python file with examples",
                            data=results['recommendations_examples'],
                            file_name=filename,
                            mime="text/x-python",
                            use_container_width=True
                        )
                    
                    with st.expander("🔍 Full JSON Response (Debug)"):
                        st.json(results)
                        
                except Exception as e:
                    st.error(f"❌ Error during evaluation: {str(e)}")
                    st.exception(e)

st.divider()
st.markdown("""
<div style='text-align: center; color: #666; padding: 2rem 0;'>
    <p><strong>Python Code Quality Evaluator</strong></p>
    <p>Powered by AI • Multi-provider support • Certification level aware</p>
    <p style='font-size: 0.8rem;'>
        💡 Tip: You only pay for what you use. Each evaluation costs ~$0.01-0.05 USD with your own API key.
    </p>
</div>
""", unsafe_allow_html=True)
