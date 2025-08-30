# 🚀 Deployment Guide for Hugging Face Spaces

This guide will walk you through deploying your HDFC Bank SmartWealth AI Assistant to Hugging Face Spaces.

## 📋 Prerequisites

- [ ] GitHub account
- [ ] Hugging Face account
- [ ] All project files ready (see checklist below)

## 📁 Files Checklist

Before deploying, ensure you have these files in your repository:

- [x] `app.py` - Main application
- [x] `requirements.txt` - Dependencies
- [x] `README.md` - Documentation
- [x] `.gitignore` - Git ignore rules
- [x] `Dockerfile` - Container configuration (optional)
- [x] `HDFC Bank SmartWealth.pdf` - Knowledge base
- [x] `twcs.csv` - Training data (optional for deployment)

## 🚀 Step 1: Upload to GitHub

### 1.1 Create GitHub Repository

1. Go to [GitHub](https://github.com) and sign in
2. Click the "+" icon → "New repository"
3. Repository name: `hdfc-bank-chatbot` (or your preferred name)
4. Make it **Public** (required for free Hugging Face Spaces)
5. Don't initialize with README (we already have one)
6. Click "Create repository"

### 1.2 Upload Files

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/hdfc-bank-chatbot.git
cd hdfc-bank-chatbot

# Copy all your files to this directory
# Then commit and push
git add .
git commit -m "Initial commit: HDFC Bank SmartWealth AI Assistant"
git push origin main
```

**Important**: Make sure your repository is public!

## 🚀 Step 2: Create Hugging Face Space

### 2.1 Access Spaces

1. Go to [Hugging Face Spaces](https://huggingface.co/spaces)
2. Sign in with your Hugging Face account
3. Click "Create new Space"

### 2.2 Configure Space

Fill in the following details:

- **Space name**: `hdfc-bank-chatbot` (or your preferred name)
- **License**: Choose appropriate license (e.g., MIT)
- **Space SDK**: Select **Gradio**
- **Space hardware**: 
  - **Free tier**: CPU (Basic)
  - **Pro tier**: GPU (T4) - recommended for better performance
- **Repository**: Connect your GitHub repository

### 2.3 Advanced Settings

- **Python version**: 3.9 or higher
- **Build command**: Leave empty (automatic)
- **Run command**: `python app.py`
- **Environment variables**: None required for basic setup

## 🚀 Step 3: Deploy and Configure

### 3.1 Initial Deployment

1. Click "Create Space"
2. Wait for the build process to complete (5-10 minutes)
3. Check the logs for any errors

### 3.2 Upload Knowledge Base

After successful deployment:

1. Go to your Space's "Files" tab
2. Upload `HDFC Bank SmartWealth.pdf`
3. Wait for the file to be processed
4. The system will automatically create the FAISS index on first run

### 3.3 Verify Deployment

1. Check the Space is running (green status)
2. Test the interface with sample questions
3. Monitor logs for any errors

## 🔧 Troubleshooting Common Issues

### Issue 1: Build Fails

**Symptoms**: Red build status, error logs

**Solutions**:
- Check `requirements.txt` for correct package versions
- Verify Python version compatibility
- Check for syntax errors in `app.py`

### Issue 2: Model Loading Fails

**Symptoms**: Space loads but shows "Model not loaded" error

**Solutions**:
- Check GPU memory availability (if using GPU)
- Verify model files are accessible
- Check internet connection for model downloads

### Issue 3: PDF Processing Error

**Symptoms**: Error when trying to process PDF

**Solutions**:
- Ensure PDF is uploaded to the Space
- Check PDF file size (max 50MB recommended)
- Verify PDF is not password-protected

### Issue 4: Memory Issues

**Symptoms**: Space crashes or shows memory errors

**Solutions**:
- Use CPU deployment for basic Spaces
- Reduce batch sizes in the code
- Enable gradient checkpointing

## 📊 Monitoring and Maintenance

### 3.1 Check Logs

- Go to your Space's "Logs" tab
- Monitor for errors and warnings
- Check resource usage

### 3.2 Performance Optimization

- **CPU Spaces**: Slower but more stable
- **GPU Spaces**: Faster inference, better user experience
- **Model Caching**: Models are cached after first load

### 3.3 Updates

To update your Space:

1. Push changes to GitHub
2. Hugging Face will automatically rebuild
3. Monitor the build process
4. Test the updated functionality

## 🔒 Security Considerations

### 3.1 Public Access

- Your Space will be publicly accessible
- No authentication required
- Monitor usage and abuse

### 3.2 Data Privacy

- No customer data is stored
- All responses are based on public documentation
- Consider adding rate limiting for production use

## 📈 Scaling and Optimization

### 3.1 Free Tier Limitations

- **CPU**: Limited to basic hardware
- **Memory**: 16GB RAM limit
- **Storage**: 50GB limit
- **Uptime**: May sleep after inactivity

### 3.2 Pro Tier Benefits

- **GPU**: T4 GPU for faster inference
- **Memory**: 32GB RAM
- **Storage**: 100GB
- **Uptime**: Always on
- **Custom domains**: Available

## 🎯 Testing Your Deployment

### 3.1 Sample Questions to Test

1. "How do I upload my CAS to SmartWealth?"
2. "What are the benefits of mutual funds?"
3. "How can I track my investments?"
4. "What documents do I need for KYC?"

### 3.2 Expected Behavior

- Professional, helpful responses
- Context-aware information from HDFC documentation
- Consistent tone matching customer service standards
- Reasonable response times (5-15 seconds)

## 📞 Getting Help

### 3.1 Hugging Face Support

- Check [Spaces Documentation](https://huggingface.co/docs/hub/spaces)
- Join [Hugging Face Community](https://huggingface.co/join)
- Report issues in Space discussions

### 3.2 GitHub Issues

- Create issues in your repository
- Document problems with logs and screenshots
- Tag issues appropriately

## 🎉 Success Checklist

- [ ] GitHub repository created and public
- [ ] All files uploaded to GitHub
- [ ] Hugging Face Space created successfully
- [ ] Space builds without errors
- [ ] PDF knowledge base uploaded
- [ ] Interface loads correctly
- [ ] Sample questions work
- [ ] Space is publicly accessible
- [ ] Performance is acceptable

## 🚀 Next Steps

After successful deployment:

1. **Share your Space**: Share the URL with stakeholders
2. **Monitor usage**: Track user interactions and feedback
3. **Iterate**: Make improvements based on user feedback
4. **Scale**: Consider upgrading to Pro tier for better performance
5. **Integrate**: Explore integration with other systems

---

**Congratulations!** 🎉 Your HDFC Bank SmartWealth AI Assistant is now live on Hugging Face Spaces!

**Your Space URL**: `https://huggingface.co/spaces/YOUR_USERNAME/hdfc-bank-chatbot`

For any issues or questions, refer to the troubleshooting section above or create an issue in your GitHub repository.
