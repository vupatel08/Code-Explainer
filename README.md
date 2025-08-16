# 🔍 Code Analyzer

> **AI-Powered GitHub Repository Analysis Tool**

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://code-analyzer.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.33.0+-red.svg)](https://streamlit.io)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

<div align="center">
  <img src="https://img.shields.io/badge/Code%20Analyzer-Powered%20by%20AI-blue?style=for-the-badge&logo=openai" alt="AI Powered"/>
</div>

---

## 🚀 Overview

**Code Analyzer** is an intelligent Streamlit application that leverages Google's Generative AI (Gemini 1.5 Pro) to provide comprehensive analysis and insights about GitHub repositories. Simply input a GitHub URL, and watch as the AI analyzes the codebase structure, explains functionality, and answers your questions about the project.

### ✨ Key Features

- **🔍 Smart Repository Analysis** - Automatically scans directory structures, README files, and source code
- **🤖 AI-Powered Explanations** - Uses Gemini 1.5 Pro for intelligent code understanding and explanations
- **💬 Interactive Chat Interface** - Ask specific questions and get detailed answers about the codebase
- **📁 Multi-Language Support** - Analyzes Python, JavaScript, HTML, CSS, and more
- **⚡ Real-time Processing** - Get instant insights without waiting
- **🎨 Beautiful Modern UI** - Clean, responsive interface with gradient styling

---

## 🛠️ Technology Stack

- **Frontend**: Streamlit
- **AI Engine**: Google Generative AI (Gemini 1.5 Pro)
- **Language**: Python 3.8+
- **APIs**: GitHub API, Google AI API
- **Styling**: Custom CSS with modern gradients

---

## 📋 Prerequisites

Before running this application, ensure you have:

- **Python 3.8 or higher** installed on your system
- **Google AI API Key** with access to Gemini 1.5 Pro
- **GitHub Personal Access Token** (optional, for private repos)
- **Git** for cloning the repository

---

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/vupatel08/Code-Explainer.git
cd Code-Explainer
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up Environment Variables

Create a `.streamlit/secrets.toml` file with your API keys:

```toml
GOOGLE_API_KEY = "your_google_ai_api_key_here"
GH_API_KEY = "your_github_token_here"  # Optional
```

**Or** set environment variables:

```bash
export GOOGLE_API_KEY="your_google_ai_api_key_here"
export GH_API_KEY="your_github_token_here"  # Optional
```

### 4. Run the Application

```bash
streamlit run app.py
```

### 5. Access the App

Open your browser and navigate to the URL displayed in the terminal (usually `http://localhost:8501`)

---

## 🔑 API Key Setup

### Google AI API Key

1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create a new API key
3. Ensure it has access to Gemini 1.5 Pro
4. Copy the key to your environment variables

### GitHub Personal Access Token (Optional)

1. Go to [GitHub Settings > Developer settings > Personal access tokens](https://github.com/settings/tokens)
2. Generate a new token with `repo` scope
3. Copy the token to your environment variables

> **Note**: The GitHub token is optional but recommended for private repositories and to avoid rate limiting.

---

## 📖 How to Use

### Step 1: Enter Repository URL
Paste a GitHub repository URL into the input field. The app supports both public and private repositories.

### Step 2: Wait for Analysis
The AI will automatically:
- Fetch repository information
- Analyze the directory structure
- Process README and source files
- Prepare the analysis

### Step 3: Ask Questions
Use the chat interface to ask specific questions about:
- Code structure and organization
- Functionality and purpose
- File relationships and dependencies
- Best practices and improvements
- Any other code-related questions

---

## 🎯 Use Cases

- **🔍 Code Review** - Quickly understand unfamiliar codebases
- **📚 Learning** - Study open-source projects and learn from them
- **🛠️ Onboarding** - Help new team members understand project structure
- **📖 Documentation** - Generate explanations for complex code
- **🔧 Debugging** - Understand code flow and identify issues
- **📈 Analysis** - Evaluate code quality and architecture

---

## 🏗️ Project Structure

```
Code-Explainer/
├── app.py                 # Main Streamlit application
├── utils.py              # GitHub API utilities and helpers
├── requirements.txt      # Python dependencies
├── README.md            # This file
├── .gitignore           # Git ignore rules
└── .streamlit/          # Streamlit configuration
    └── secrets.example.toml  # Example secrets file
```

---

## 🔧 Configuration

### Environment Variables

| Variable | Description | Required | Default |
|----------|-------------|----------|---------|
| `GOOGLE_API_KEY` | Google AI API key | ✅ Yes | None |
| `GH_API_KEY` | GitHub personal access token | ❌ No | None |

### Streamlit Configuration

The app uses Streamlit's built-in configuration with:
- **Wide layout** for better content display
- **Collapsed sidebar** for cleaner interface
- **Custom page icon** and title

---

## 🚀 Deployment

### Streamlit Cloud (Recommended)

1. Fork this repository
2. Connect your Streamlit Cloud account
3. Deploy with your API keys in the secrets management

### Heroku

1. Create a `Procfile` with: `web: streamlit run app.py`
2. Set environment variables in Heroku dashboard
3. Deploy using Heroku CLI or GitHub integration

### Local Deployment

```bash
streamlit run app.py --server.port 8080 --server.address 0.0.0.0
```

---

## 🤝 Contributing

We welcome contributions! Here's how you can help:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** your changes (`git commit -m 'Add amazing feature'`)
4. **Push** to the branch (`git push origin feature/amazing-feature`)
5. **Open** a Pull Request

### Development Setup

```bash
# Clone and setup
git clone https://github.com/vupatel08/Code-Explainer.git
cd Code-Explainer

# Install development dependencies
pip install -r requirements.txt

# Run in development mode
streamlit run app.py --server.runOnSave true
```

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **Google AI** for providing the Gemini 1.5 Pro model
- **Streamlit** for the amazing web app framework
- **GitHub** for the comprehensive API
- **Open Source Community** for inspiration and support

---

## 📞 Support & Questions

- **Issues**: [GitHub Issues](https://github.com/vupatel08/Code-Explainer/issues)
- **Discussions**: [GitHub Discussions](https://github.com/vupatel08/Code-Explainer/discussions)
- **Email**: Reach out through GitHub

---

<div align="center">
  <p><strong>Made with ❤️ by the Code Analyzer Team</strong></p>
  <p>If you find this project helpful, please give it a ⭐ star!</p>
</div>
