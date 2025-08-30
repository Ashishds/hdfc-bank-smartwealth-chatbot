# 🏦 HDFC Bank SmartWealth AI Assistant

An intelligent customer support chatbot powered by fine-tuned language models and Retrieval-Augmented Generation (RAG) for HDFC Bank SmartWealth services.

## 🚀 Features

- **AI-Powered Support**: Fine-tuned language model for professional customer service responses
- **RAG Integration**: Retrieves relevant information from HDFC Bank SmartWealth documentation
- **Dual Interface**: Chat mode and single query mode
- **Professional Responses**: Trained on customer support data for accurate financial guidance
- **PDF Knowledge Base**: Processes and indexes HDFC Bank SmartWealth PDF documentation

## 🛠️ Technology Stack

- **Language Model**: Google Gemma-2-2B-IT (fine-tuned with LoRA)
- **Embeddings**: BAAI/bge-base-en-v1.5
- **Vector Database**: FAISS for similarity search
- **Framework**: Gradio for web interface
- **Quantization**: 4-bit quantization for memory efficiency
- **Fine-tuning**: PEFT/LoRA for efficient model adaptation

## 📁 Project Structure

```
hdfc_bank_chatbot/
├── app.py                 # Main application file
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── HDFC Bank SmartWealth.pdf  # Knowledge base PDF
├── twcs.csv              # Training data (customer support conversations)
└── finetuned_lora_tweet_reply/  # Fine-tuned model weights (optional)
```

## 🚀 Deployment on Hugging Face Spaces

### 1. Upload to GitHub

1. Create a new GitHub repository
2. Upload all files to the repository
3. Ensure the repository is public

### 2. Create Hugging Face Space

1. Go to [Hugging Face Spaces](https://huggingface.co/spaces)
2. Click "Create new Space"
3. Choose "Gradio" as the SDK
4. Connect your GitHub repository
5. Set the following configuration:

**Space Settings:**
- **Hardware**: CPU (Basic) or GPU (Pro) if available
- **Python Version**: 3.9 or higher
- **Build Command**: Leave empty (automatic)
- **Run Command**: `python app.py`

### 3. Required Files for Deployment

The Space will automatically detect and use:
- `app.py` - Main application
- `requirements.txt` - Dependencies
- `README.md` - Documentation

### 4. Upload Knowledge Base

After creating the Space:
1. Upload `HDFC Bank SmartWealth.pdf` to the Space's Files tab
2. The system will automatically process and index the PDF on first run

## 🔧 Local Development

### Prerequisites

- Python 3.9+
- CUDA-compatible GPU (recommended)
- 8GB+ RAM

### Installation

```bash
# Clone repository
git clone <your-repo-url>
cd hdfc_bank_chatbot

# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

### Environment Variables

```bash
# Optional: Hugging Face token for model access
export HUGGINGFACE_TOKEN="your_token_here"
```

## 📊 Model Training

The chatbot uses a fine-tuned model trained on customer support conversations:

1. **Data Source**: Twitter customer support conversations (`twcs.csv`)
2. **Fine-tuning**: LoRA (Low-Rank Adaptation) for efficiency
3. **Model**: Google Gemma-2-2B-IT base model
4. **Training**: Supervised fine-tuning on instruction-response pairs

## 🎯 Usage Examples

### Sample Questions

- "How do I upload my CAS to SmartWealth?"
- "What are the benefits of mutual funds?"
- "How can I track my investments?"
- "What documents do I need for KYC?"
- "How do I redeem my mutual fund units?"

### Response Quality

The system provides:
- Professional and helpful responses
- Context-aware information from HDFC documentation
- Consistent tone matching HDFC Bank's customer service standards
- Accurate financial information within the scope of SmartWealth services

## 🔒 Security & Compliance

- **Data Privacy**: No customer data is stored or transmitted
- **Financial Information**: Responses are based on public documentation only
- **Professional Standards**: Trained on professional customer service interactions
- **Disclaimer**: For official information, always refer to HDFC Bank directly

## 🐛 Troubleshooting

### Common Issues

1. **Model Loading Failed**
   - Check GPU memory availability
   - Verify model files are accessible
   - Check internet connection for model downloads

2. **PDF Processing Error**
   - Ensure PDF file is uploaded to the Space
   - Check PDF file size (max 50MB recommended)
   - Verify PDF is not password-protected

3. **Memory Issues**
   - Use CPU deployment for basic Spaces
   - Reduce batch sizes in the code
   - Enable gradient checkpointing

### Performance Optimization

- **GPU Deployment**: Significantly faster inference
- **Model Quantization**: Already optimized with 4-bit quantization
- **Batch Processing**: Efficient handling of multiple queries
- **Caching**: FAISS index for fast retrieval

## 📈 Future Enhancements

- [ ] Multi-language support
- [ ] Voice interface integration
- [ ] Real-time market data integration
- [ ] Personalized investment recommendations
- [ ] Mobile app integration
- [ ] Advanced analytics dashboard

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is for educational and demonstration purposes. HDFC Bank branding and services are trademarks of HDFC Bank Limited.

## 📞 Support

For technical issues:
- Create an issue in the GitHub repository
- Check the Hugging Face Space logs
- Review the troubleshooting section above

For HDFC Bank services:
- Visit [HDFC Bank Official Website](https://www.hdfcbank.com/)
- Contact HDFC Bank Customer Care
- Visit your nearest HDFC Bank branch

---

**Disclaimer**: This AI assistant is a demonstration project and should not be considered as official financial advice. Always consult with qualified financial professionals and refer to official HDFC Bank documentation for accurate information.
