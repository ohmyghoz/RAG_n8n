import streamlit as st
import requests
import json
from datetime import datetime
import uuid

# Page configuration
st.set_page_config(
    page_title="OJK Chatbot Assistant",
    page_icon="🏛️",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stTextInput > div > div > input {
        background-color: #f0f2f6;
        border-radius: 10px;
        padding: 12px;
    }
    .chat-message {
        padding: 1.5rem;
        border-radius: 12px;
        margin-bottom: 1.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .chat-message.user {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        margin-left: 2rem;
    }
    .chat-message.assistant {
        background-color: #ffffff;
        border: 1px solid #e0e0e0;
        margin-right: 2rem;
    }
    .message-header {
        font-weight: 600;
        margin-bottom: 0.5rem;
        font-size: 0.9rem;
    }
    .message-content {
        line-height: 1.6;
    }
    .timestamp {
        font-size: 0.75rem;
        opacity: 0.7;
        margin-top: 0.5rem;
    }
    .header-container {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 12px;
        margin-bottom: 2rem;
        color: white;
    }
    .status-indicator {
        display: inline-block;
        width: 10px;
        height: 10px;
        border-radius: 50%;
        margin-right: 8px;
    }
    .status-connected {
        background-color: #4CAF50;
        box-shadow: 0 0 10px #4CAF50;
    }
    .status-disconnected {
        background-color: #f44336;
        box-shadow: 0 0 10px #f44336;
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "webhook_url" not in st.session_state:
    st.session_state.webhook_url = ""

# Sidebar Configuration
with st.sidebar:
    st.title("⚙️ Konfigurasi")
    
    st.markdown("### 🔗 n8n Webhook URL")
    webhook_url = st.text_input(
        "URL Webhook",
        value=st.session_state.webhook_url,
        placeholder="https://your-n8n.app.n8n.cloud/webhook/...",
        help="Masukkan webhook URL dari n8n Chat Trigger",
        label_visibility="collapsed"
    )
    
    if webhook_url:
        st.session_state.webhook_url = webhook_url
        st.success("✅ Webhook terkonfigurasi")
    else:
        st.warning("⚠️ Harap masukkan webhook URL")
    
    st.markdown("---")
    
    # Settings
    st.markdown("### ⚡ Pengaturan")
    timeout = st.slider("Timeout (detik)", 10, 120, 60)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🗑️ Hapus Chat", use_container_width=True):
            st.session_state.messages = []
            st.rerun()
    
    with col2:
        if st.button("🔄 Reset Session", use_container_width=True):
            st.session_state.session_id = str(uuid.uuid4())
            st.session_state.messages = []
            st.rerun()
    
    st.markdown("---")
    
    # Session Info
    st.markdown("### 📊 Info Sesi")
    st.caption(f"Session ID: `{st.session_state.session_id[:8]}...`")
    st.caption(f"Total Pesan: {len(st.session_state.messages)}")
    
    st.markdown("---")
    
    # Export Chat
    if st.session_state.messages:
        st.markdown("### 💾 Ekspor Chat")
        chat_export = json.dumps(st.session_state.messages, indent=2, ensure_ascii=False)
        st.download_button(
            label="📥 Download Chat History",
            data=chat_export,
            file_name=f"chat_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            mime="application/json",
            use_container_width=True
        )
    
    st.markdown("---")
    st.caption("🏛️ OJK RAG Chatbot")
    st.caption("Powered by n8n & Streamlit")

# Main Header
st.markdown("""
    <div class="header-container">
        <h1>🏛️ Asisten Chatbot OJK</h1>
        <p style="margin-bottom: 0;">Tanyakan tentang Peraturan OJK (POJK)</p>
    </div>
    """, unsafe_allow_html=True)

# Connection Status
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    if st.session_state.webhook_url:
        st.markdown(
            f'<div style="text-align: center; padding: 0.5rem; background-color: #e8f5e9; border-radius: 8px;">'
            f'<span class="status-indicator status-connected"></span>'
            f'<span style="color: #2e7d32; font-weight: 500;">Terhubung ke n8n</span>'
            f'</div>',
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f'<div style="text-align: center; padding: 0.5rem; background-color: #ffebee; border-radius: 8px;">'
            f'<span class="status-indicator status-disconnected"></span>'
            f'<span style="color: #c62828; font-weight: 500;">Tidak Terhubung</span>'
            f'</div>',
            unsafe_allow_html=True
        )

st.markdown("<br>", unsafe_allow_html=True)

# Display chat messages
for message in st.session_state.messages:
    role_display = "👤 Anda" if message["role"] == "user" else "🤖 Asisten OJK"
    
    st.markdown(
        f"""
        <div class="chat-message {message['role']}">
            <div class="message-header">{role_display}</div>
            <div class="message-content">{message['content']}</div>
            <div class="timestamp">{message.get('timestamp', '')}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

# Chat input
if prompt := st.chat_input("💬 Ketik pertanyaan Anda tentang POJK..."):
    if not st.session_state.webhook_url:
        st.error("❌ Harap konfigurasikan webhook URL di sidebar terlebih dahulu!")
    else:
        # Add user message
        timestamp = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        st.session_state.messages.append({
            "role": "user",
            "content": prompt,
            "timestamp": timestamp
        })
        
        # Display user message
        st.markdown(
            f"""
            <div class="chat-message user">
                <div class="message-header">👤 Anda</div>
                <div class="message-content">{prompt}</div>
                <div class="timestamp">{timestamp}</div>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        # Send to n8n and get response
        with st.spinner("🤔 Sedang mencari informasi..."):
            try:
                # Prepare payload for n8n Chat Trigger
                # The Chat Trigger expects a specific format
                payload = {
                    "chatInput": prompt,
                    "sessionId": st.session_state.session_id,
                    "action": "sendMessage"
                }
                
                # Send POST request to n8n webhook
                response = requests.post(
                    st.session_state.webhook_url,
                    json=payload,
                    headers={
                        "Content-Type": "application/json",
                        "Accept": "application/json"
                    },
                    timeout=timeout
                )
                
                response.raise_for_status()
                
                # Parse response from n8n
                response_data = response.json()
                
                # Extract AI response based on n8n Chat Trigger response format
                # The response can be in different formats, so we handle multiple cases
                if isinstance(response_data, dict):
                    # Try different possible response formats
                    ai_response = (
                        response_data.get("output") or 
                        response_data.get("response") or 
                        response_data.get("text") or 
                        response_data.get("message") or
                        str(response_data)
                    )
                elif isinstance(response_data, list) and len(response_data) > 0:
                    # If response is a list, take the first item
                    first_item = response_data[0]
                    if isinstance(first_item, dict):
                        ai_response = (
                            first_item.get("output") or 
                            first_item.get("response") or 
                            first_item.get("text") or
                            str(first_item)
                        )
                    else:
                        ai_response = str(first_item)
                else:
                    ai_response = str(response_data)
                
                # Display AI response
                response_timestamp = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
                
                st.markdown(
                    f"""
                    <div class="chat-message assistant">
                        <div class="message-header">🤖 Asisten OJK</div>
                        <div class="message-content">{ai_response}</div>
                        <div class="timestamp">{response_timestamp}</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                
                # Add AI response to chat history
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": ai_response,
                    "timestamp": response_timestamp
                })
                
            except requests.exceptions.Timeout:
                error_msg = "⏱️ Koneksi timeout. Silakan coba lagi atau tingkatkan timeout di pengaturan."
                st.error(error_msg)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_msg,
                    "timestamp": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
                })
                
            except requests.exceptions.ConnectionError:
                error_msg = "🔌 Gagal terhubung ke n8n. Pastikan webhook URL benar dan n8n workflow aktif."
                st.error(error_msg)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_msg,
                    "timestamp": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
                })
                
            except requests.exceptions.RequestException as e:
                error_msg = f"❌ Error: {str(e)}"
                st.error(error_msg)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_msg,
                    "timestamp": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
                })
                
            except Exception as e:
                error_msg = f"⚠️ Terjadi kesalahan: {str(e)}"
                st.error(error_msg)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_msg,
                    "timestamp": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
                })

# Footer with instructions
st.markdown("---")
with st.expander("ℹ️ Cara Menggunakan"):
    st.markdown("""
    ### Panduan Penggunaan:
    
    1. **Konfigurasi Webhook**
       - Buka sidebar (klik panah di kiri atas)
       - Masukkan webhook URL dari n8n Chat Trigger Anda
       - URL biasanya seperti: `https://your-n8n.app.n8n.cloud/webhook/525f05e5-dc5e-4159-b92e-610a1ff44c08`
    
    2. **Mulai Bertanya**
       - Ketik pertanyaan Anda tentang POJK di kotak chat
       - Asisten akan mencari informasi dari dokumen yang sudah di-embed
       - Jawaban akan mencantumkan referensi file, pasal, dan ayat
    
    3. **Fitur Tambahan**
       - **Hapus Chat**: Menghapus riwayat percakapan
       - **Reset Session**: Memulai sesi baru dengan session ID baru
       - **Download Chat**: Ekspor riwayat chat dalam format JSON
    
    ### Contoh Pertanyaan:
    - "Apa itu POJK tentang perlindungan konsumen?"
    - "Jelaskan ketentuan modal minimum untuk bank"
    - "Apa saja kewajiban perusahaan pembiayaan?"
    
    ### Tips:
    - Pertanyaan yang spesifik akan mendapat jawaban lebih akurat
    - Chatbot akan memberikan referensi dari dokumen POJK yang relevan
    - Session ID membantu menjaga konteks percakapan
    """)

with st.expander("🔧 Troubleshooting"):
    st.markdown("""
    ### Masalah Umum:
    
    **❌ Gagal terhubung ke n8n**
    - Pastikan workflow n8n sudah **diaktifkan** (toggle di kanan atas workflow)
    - Periksa webhook URL sudah benar
    - Coba akses webhook URL di browser untuk memastikan dapat diakses
    
    **⏱️ Timeout**
    - Tingkatkan timeout di pengaturan sidebar
    - Periksa apakah Pinecone vector store merespons dengan baik
    - Pastikan OpenAI API key masih valid
    
    **🤔 Jawaban tidak relevan**
    - Pastikan dokumen sudah di-embed ke Pinecone
    - Periksa topK value di workflow (jumlah dokumen yang diambil)
    - Coba pertanyaan yang lebih spesifik
    
    **🔑 Error API**
    - Periksa credential OpenAI di n8n masih aktif
    - Periksa credential Pinecone di n8n masih aktif
    - Cek quota API Anda
    """)