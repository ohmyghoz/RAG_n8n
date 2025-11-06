# RAG Streamlit Application

A Retrieval-Augmented Generation (RAG) chatbot built with Streamlit and Google Cloud Vertex AI that provides intelligent responses using your knowledge base.

## Features

- 🤖 Interactive chatbot interface with conversation memory
- 📚 Support for multiple knowledge corpora
- 🔧 Configurable API settings through sidebar
- 💬 Real-time conversation history
- 🌐 Built with Streamlit for easy deployment

## Prerequisites

- Google Cloud Platform account with Vertex AI API enabled
- Python 3.8 or higher
- Valid GCP service account credentials

## Installation

1. Clone this repository:
   ```bash
   git clone <your-repo-url>
   cd RAGsample
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirement.txt
   ```

3. Set up your Google Cloud credentials:
   - Create a service account in your GCP project
   - Download the service account key JSON file
   - Set the environment variable:
     ```bash
     export GOOGLE_APPLICATION_CREDENTIALS="path/to/your/credentials.json"
     ```

## Configuration

1. Launch the Streamlit application:
   ```bash
   streamlit run rag_streamlit.py
   ```

2. In the sidebar, configure:
   - **GCP Project ID**: Your Google Cloud Project ID
   - **Location**: GCP region (default: us-central1)
   - **Knowledge Base**: Choose between available corpora
   - **Corpus Display Name**: Name for your knowledge corpus
   - **RAG Corpus Name**: Technical name for the RAG corpus

## Usage

1. Configure your API settings in the sidebar
2. Select your preferred knowledge corpus
3. Start chatting! Type your questions in the chat input
4. View conversation history and responses in real-time

## Project Structure

```
RAGsample/
├── rag_streamlit.py    # Main Streamlit application
├── requirement.txt     # Python dependencies
└── README.md          # Project documentation
```

## Dependencies

- `streamlit>=1.28.0` - Web app framework
- `google-generativeai>=0.3.0` - Google AI integration
- `google-cloud-aiplatform>=1.38.0` - Vertex AI platform
- `protobuf>=4.25.0` - Protocol buffers
- `google-auth>=2.23.0` - Google authentication
- `vertexai>=1.38.0` - Vertex AI SDK

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Support

If you encounter any issues or have questions, please open an issue on GitHub.# RAG_n8n
