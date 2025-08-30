import os
import math
import torch
import re
import pickle
import numpy as np
import pandas as pd
from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig
from peft import PeftModel, prepare_model_for_kbit_training
from sentence_transformers import SentenceTransformer
import faiss
from pypdf import PdfReader
import gradio as gr
from emoji import is_emoji
from huggingface_hub import login

# Configuration
MODEL_NAME = "google/gemma-2-2b-it"
EMBED_MODEL_NAME = "BAAI/bge-base-en-v1.5"
MAX_LENGTH = 512
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# Initialize global variables
model_for_infer = None
tokenizer = None
embedder = None
index = None
chunks = None

def is_english(text):
    """Check if text is mostly English or valid emoji"""
    try:
        text.encode(encoding='utf-8').decode('ascii')
    except UnicodeDecodeError:
        return all(is_emoji(char) or ord(char) < 128 for char in text)
    else:
        return True

def clean_text(text):
    """Apply profanity/ad/English filtering + strip spaces"""
    if not isinstance(text, str) or text.strip() == "":
        return None

    inappropriate_pattern = re.compile(r'\b(fuck|fucking|shit|idiot|ass)\b', re.IGNORECASE)
    advertisement_pattern = re.compile(r'\b(promo|discount|sale)\b', re.IGNORECASE)

    if inappropriate_pattern.search(text):
        return None
    if advertisement_pattern.search(text):
        return None
    if not is_english(text):
        return None

    text = re.sub(r'\s+', ' ', text).strip()
    return text

def chunk_text(text, chunk_size=800, overlap=200):
    """Simple chunking (characters)"""
    chunks = []
    start = 0
    while start < len(text):
        end = min(start + chunk_size, len(text))
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        start += chunk_size - overlap
    return chunks

def load_or_create_index():
    """Load existing index or create new one from PDF"""
    global index, chunks, embedder
    
    # Initialize embedder
    embedder = SentenceTransformer(EMBED_MODEL_NAME)
    
    # Try to load existing index
    if os.path.exists("hdfc_smartwealth.index") and os.path.exists("hdfc_chunks.pkl"):
        try:
            index = faiss.read_index("hdfc_smartwealth.index")
            with open("hdfc_chunks.pkl", "rb") as f:
                chunks = pickle.load(f)
            print("✅ Loaded existing FAISS index and chunks")
            return True
        except Exception as e:
            print(f"❌ Failed to load existing index: {e}")
    
    # Create new index from PDF
    pdf_path = "HDFC Bank SmartWealth.pdf"
    if not os.path.exists(pdf_path):
        print(f"❌ PDF file not found: {pdf_path}")
        print("Please upload 'HDFC Bank SmartWealth.pdf' to the Space")
        return False
    
    try:
        print("📖 Reading PDF and creating index...")
        reader = PdfReader(pdf_path)
        full_text = []
        for page in reader.pages:
            txt = page.extract_text()
            if txt:
                full_text.append(txt)
        full_text = "\n\n".join(full_text)[:5_000_000]  # limit size
        
        chunks = chunk_text(full_text, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP)
        print(f"📝 Created {len(chunks)} text chunks")
        
        embeddings = embedder.encode(chunks, show_progress_bar=True, convert_to_numpy=True)
        dim = embeddings.shape[1]
        
        index = faiss.IndexFlatIP(dim)
        faiss.normalize_L2(embeddings)
        index.add(embeddings)
        
        # Save index & chunks
        faiss.write_index(index, "hdfc_smartwealth.index")
        with open("hdfc_chunks.pkl", "wb") as f:
            pickle.dump(chunks, f)
        
        print("✅ Created and saved FAISS index")
        return True
        
    except Exception as e:
        print(f"❌ Failed to create index: {e}")
        return False

def load_model():
    """Load the fine-tuned model"""
    global model_for_infer, tokenizer
    
    try:
        print("🤖 Loading model...")
        
        # Check if LoRA adapter exists
        if os.path.exists("finetuned_lora_tweet_reply"):
            print("📁 Loading fine-tuned LoRA adapter...")
            
            # Load base model in 4-bit
            bnb_config = BitsAndBytesConfig(
                load_in_4bit=True,
                bnb_4bit_use_double_quant=True,
                bnb_4bit_quant_type="nf4",
                bnb_4bit_compute_dtype=torch.float16
            )
            
            base_model = AutoModelForCausalLM.from_pretrained(
                MODEL_NAME,
                device_map="auto",
                trust_remote_code=True,
                quantization_config=bnb_config
            )
            
            # Attach LoRA adapter
            model_for_infer = PeftModel.from_pretrained(base_model, "finetuned_lora_tweet_reply")
            print("✅ Loaded fine-tuned model with LoRA adapter")
            
        else:
            print("📁 No fine-tuned model found, loading base model...")
            # Load base model only
            bnb_config = BitsAndBytesConfig(
                load_in_4bit=True,
                bnb_4bit_use_double_quant=True,
                bnb_4bit_quant_type="nf4",
                bnb_4bit_compute_dtype=torch.float16
            )
            
            model_for_infer = AutoModelForCausalLM.from_pretrained(
                MODEL_NAME,
                device_map="auto",
                trust_remote_code=True,
                quantization_config=bnb_config
            )
            print("✅ Loaded base model")
        
        # Load tokenizer
        tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME, use_fast=False)
        if tokenizer.pad_token_id is None:
            tokenizer.pad_token_id = tokenizer.eos_token_id
        
        return True
        
    except Exception as e:
        print(f"❌ Failed to load model: {e}")
        return False

def retrieve(query, top_k=3):
    """Retrieve relevant chunks for a query"""
    if index is None or chunks is None:
        return []
    
    try:
        q_emb = embedder.encode([query], convert_to_numpy=True)
        faiss.normalize_L2(q_emb)
        D, I = index.search(q_emb, top_k)
        results = [{"score": float(D[0][i]), "text": chunks[I[0][i]]} for i in range(len(I[0]))]
        return results
    except Exception as e:
        print(f"❌ Retrieval failed: {e}")
        return []

def make_rag_prompt(query, retrieved):
    """Create RAG prompt with retrieved context"""
    if retrieved:
        sources_text = "\n\n".join([f"Source[{i+1}]: {r['text']}" for i, r in enumerate(retrieved)])
        prompt = (
            "[INST] You are a helpful, professional customer support assistant for HDFC Bank SmartWealth.\n\n"
            f"Context:\n{sources_text}\n\n"
            f"Question: {query}\n[/INST]\n"
        )
    else:
        prompt = (
            "[INST] You are a helpful, professional customer support assistant for HDFC Bank SmartWealth.\n\n"
            f"Question: {query}\n[/INST]\n"
        )
    return prompt

def generate_reply(query, use_rag=True, top_k=3, max_new_tokens=160, temperature=0.2):
    """Generate a reply using the model"""
    if model_for_infer is None or tokenizer is None:
        return "Model not loaded yet. Please wait...", []
    
    try:
        if use_rag:
            retrieved = retrieve(query, top_k=top_k)
        else:
            retrieved = []
        
        prompt = make_rag_prompt(query, retrieved)
        inputs = tokenizer(prompt, return_tensors="pt").to(next(model_for_infer.parameters()).device)
        
        with torch.no_grad():
            outputs = model_for_infer.generate(
                **inputs,
                max_new_tokens=max_new_tokens,
                do_sample=True,
                temperature=temperature,
                top_p=0.95,
                eos_token_id=tokenizer.eos_token_id,
                pad_token_id=tokenizer.pad_token_id
            )
        
        answer = tokenizer.decode(outputs[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True)
        return answer.strip(), retrieved
        
    except Exception as e:
        print(f"❌ Generation failed: {e}")
        return f"Sorry, I encountered an error: {str(e)}", []

def respond_public(query):
    """Public interface for the chatbot"""
    ans, _ = generate_reply(query, use_rag=True, top_k=3, max_new_tokens=160, temperature=0.7)
    return ans

def chatbot_interface(user_query, history=[]):
    """Chat interface for the chatbot"""
    ans, _ = generate_reply(
        user_query, use_rag=True, top_k=3,
        max_new_tokens=160, temperature=0.7
    )
    history.append((user_query, ans))
    return history, history

# Initialize the system
def initialize_system():
    """Initialize the system components"""
    print("🚀 Initializing HDFC Bank SmartWealth Assistant...")
    
    # Load model first
    if not load_model():
        print("❌ Failed to initialize model")
        return False
    
    # Load or create index
    if not load_or_create_index():
        print("❌ Failed to initialize index")
        return False
    
    print("✅ System initialized successfully!")
    return True

# Gradio interface
def create_interface():
    """Create the Gradio interface"""
    custom_css = """
    #title h2 {
        font-size: 28px;
    }
    textarea {
        font-size: 16px !important;
    }
    """
    
    with gr.Blocks(theme=gr.themes.Soft(), css=custom_css) as demo:
        gr.Markdown(
            """
            <h2 style='text-align: center;'>🏦 HDFC Bank SmartWealth Assistant</h2>
            <p style='text-align: center;'>Powered by AI - Your Financial Support Companion</p>
            <p style='text-align: center; font-size: 14px; color: #666;'>
                Ask me anything about HDFC Bank SmartWealth services, mutual funds, investments, and more!
            </p>
            """,
            elem_id="title"
        )
        
        with gr.Tabs():
            with gr.TabItem("💬 Chat"):
                chatbot = gr.Chatbot(height=500, label="Chat History")
                msg = gr.Textbox(
                    placeholder="Ask about HDFC Bank SmartWealth services...",
                    label="Your Question"
                )
                clear = gr.Button("Clear Chat", variant="secondary")
                
                state = gr.State([])
                
                msg.submit(chatbot_interface, [msg, state], [chatbot, state])
                msg.submit(lambda: "", None, msg)
                clear.click(lambda: ([], []), None, [chatbot, state])
            
            with gr.TabItem("📝 Single Query"):
                with gr.Row():
                    with gr.Column(scale=1):
                        query = gr.Textbox(
                            label="Ask your question",
                            placeholder="e.g., How do I upload my CAS to SmartWealth?",
                            lines=4
                        )
                        submit = gr.Button("Get Answer", variant="primary")
                    with gr.Column(scale=1):
                        output = gr.Textbox(
                            label="AI Response",
                            lines=8
                        )
                
                submit.click(respond_public, inputs=query, outputs=output)
        
        gr.Markdown(
            """
            ---
            **Note:** This assistant is trained on HDFC Bank SmartWealth documentation and customer support data.
            For official information, please visit [HDFC Bank](https://www.hdfcbank.com/).
            """
        )
    
    return demo

# Main execution
if __name__ == "__main__":
    # Initialize system
    if initialize_system():
        # Create and launch interface
        demo = create_interface()
        demo.launch(
            server_name="0.0.0.0",
            server_port=7860,
            share=False
        )
    else:
        print("❌ Failed to initialize system. Please check the logs.")
