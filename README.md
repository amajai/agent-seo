# 🚀 Agent SEO

A comprehensive AI Agent-powered SEO analysis tool that provides technical insights, content optimization recommendations, and actionable improvements for websites.

![Agent SEO Screenshot](resources/screen.png)

## ✨ Features

### 🔍 **Comprehensive Analysis**
- **Technical SEO Analysis**: Lighthouse scores, Core Web Vitals, performance metrics
- **Content Analysis**: AI-powered content evaluation and optimization suggestions
- **Smart Recommendations**: Prioritized actionable improvements (HIGH/MEDIUM/LOW)
- **Interactive Charts**: Visual representation of performance scores

### 🤖 **AI-Powered Insights**
- **Technical SEO Engineer**: Analyzes Core Web Vitals and performance data
- **Content SEO Specialist**: Evaluates content quality and optimization opportunities
- **Senior SEO Strategy Consultant**: Generates prioritized recommendations with business impact focus

### 📊 **Beautiful Interface**
- Modern Streamlit web interface with tabbed navigation
- Real-time progress tracking during analysis
- Downloadable reports with timestamp
- Responsive design with professional styling

## 🛠️ Architecture

![Workflow Diagram](resources/workflow.png)

### AI Agent Roles

1. **Technical SEO Engineer**: Analyzes performance data and Core Web Vitals
2. **Content SEO Specialist**: Evaluates content quality and keyword optimization
3. **Senior SEO Strategy Consultant**: Creates prioritized recommendations

### Workflow Steps

1. **URL Validation**: Ensures URL accessibility
2. **PageSpeed Data Fetching**: Retrieves Lighthouse metrics
3. **Technical Analysis**: Processes performance data
4. **Content Analysis**: AI evaluation of content elements
5. **Recommendation Generation**: Prioritized improvement suggestions
6. **Report Creation**: Formatted output with markdown

## 🚀 Quick Start

### Prerequisites
- Python 3.13+
- [uv](https://github.com/astral-sh/uv) package manager
- Google PageSpeed Insights API key

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd agent-seo
   ```

2. **Install dependencies**
   ```bash
   uv sync
   ```

3. **Set up environment variables**
   Copy `.env.example` to `.env` and configure:
   ```bash
   cp .env.example .env
   ```
   
   Update the following variables in `.env`:
   ```env
   # Required API Keys
   GOOGLE_PAGESPEED_KEY=your_pagespeed_api_key_here
   GOOGLE_API_KEY=your_google_ai_api_key_here
   
   # Optional: OpenAI Configuration
   OPENAI_API_KEY=your_openai_api_key_here
   
   # LLM Configuration (optional - defaults shown)
   LLM_PROVIDER=google_genai
   LLM_MODEL=gemini-2.5-flash
   LLM_TEMPERATURE=0.1
   ```

4. **Run the application**
   ```bash
   uv run streamlit run streamlit_app.py
   ```

5. **Open your browser**
   Navigate to `http://localhost:8501`

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `GOOGLE_PAGESPEED_KEY` | Google PageSpeed Insights API key | - | ✅ Yes |
| `GOOGLE_API_KEY` | Google AI/Gemini API key | - | ✅ Yes |
| `OPENAI_API_KEY` | OpenAI API key (if using OpenAI provider) | - | ⚠️ Optional |
| `LLM_PROVIDER` | LLM provider (google_genai, openai) | google_genai | ⚠️ Optional |
| `LLM_MODEL` | LLM model name | gemini-2.5-flash | ⚠️ Optional |
| `LLM_TEMPERATURE` | LLM temperature setting (0.0-1.0) | 0.1 | ⚠️ Optional |

### Getting API Keys

#### Google PageSpeed Insights API
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Enable the PageSpeed Insights API
3. Create credentials (API Key)
4. Add the key to your `.env` file as `GOOGLE_PAGESPEED_KEY`

#### Google AI/Gemini API
1. Go to [Google AI Studio](https://aistudio.google.com/)
2. Create an API key
3. Add the key to your `.env` file as `GOOGLE_API_KEY`

#### OpenAI API (Optional)
1. Go to [OpenAI Platform](https://platform.openai.com/api-keys)
2. Create an API key
3. Add the key to your `.env` file as `OPENAI_API_KEY`
4. Set `LLM_PROVIDER=openai` to use OpenAI instead of Google AI

## 📖 Usage

1. **Enter Website URL**: Input the website you want to analyze
2. **Click Analyze**: Wait 30-60 seconds for comprehensive analysis
3. **View Results**: Explore different tabs:
   - **📊 Technical Analysis**: Lighthouse scores and Core Web Vitals
   - **📝 Content Analysis**: AI-generated content insights
   - **🎯 Recommendations**: Prioritized improvement suggestions
   - **📄 Full Report**: Complete analysis with download option

## 📁 Project Structure

```
agent-seo/
├── streamlit_app.py          # Main Streamlit application
├── seo_agent_workflow.py     # LangGraph workflow definition
├── seo_extractor.py          # PageSpeed data processing
├── utils.py                  # Utility functions and LLM setup
├── resources/
│   ├── workflow.png         # Architecture diagram
│   └── screen.png           # Application screenshot
├── pyproject.toml           # Project dependencies
├── .env                     # Environment variables
├── .env.example            # Environment template
└── README.md               # This file
```

## 🧪 Development

### Core Components

- **`seo_agent_workflow.py`**: Main workflow using LangGraph
- **`streamlit_app.py`**: Web interface and user experience
- **`seo_extractor.py`**: PageSpeed data extraction utilities
- **`utils.py`**: LLM configuration and utility functions

## 📝 Example Output

The tool generates comprehensive reports including:

- **Performance Scores**: 0-100% ratings for Performance, SEO, Accessibility, Best Practices
- **Core Web Vitals**: LCP, FCP, CLS, TBT with pass/fail indicators
- **Technical Issues**: Specific problems with impact assessment
- **Content Recommendations**: Title, meta description, content optimization
- **Priority Actions**: HIGH/MEDIUM/LOW prioritized improvement list
