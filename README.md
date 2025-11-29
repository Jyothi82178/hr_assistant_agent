# HR Assistant Agent 🤖

An AI-powered chatbot that answers employee questions about HR policies, leave, benefits, and company guidelines.

## Overview

This HR Assistant Agent is built for the 48-Hour AI Agent Development Challenge. It searches through a knowledge base of company policies and provides intelligent responses to employee queries about:
- Leave policies
- Health insurance
- Remote work policies
- Performance bonuses
- Professional development

## Features

✅ **Policy Search** - Search through company HR policies
✅ **Intelligent Responses** - Get answers based on policies
✅ **Easy UI** - Simple web interface using Streamlit
✅ **Knowledge Base** - Customizable policy database
✅ **Real-time Chat** - Interactive chat with the agent

## Tech Stack

- **Frontend**: Streamlit (Python web framework)
- **Backend**: Python
- **AI/NLP**: LangChain, OpenAI
- **Secrets Management**: python-dotenv
- **Version Control**: Git/GitHub

## Installation

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)
- Git

### Setup Instructions

1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/hr_assistant_agent.git
cd hr_assistant_agent
```

2. **Create virtual environment**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run the application**
```bash
streamlit run app.py
```

5. **Open in browser**
```
http://localhost:8501
```

## Usage

1. Open the application in your browser
2. Type your HR question in the text input
3. The agent searches the knowledge base
4. Get an intelligent response based on policies
5. View which policies were used for the response

### Example Questions

- "How many leave days do I get per year?"
- "What does the health insurance cover?"
- "Can I work from home?"
- "How is the performance bonus calculated?"
- "What's the professional development budget?"

## Project Structure

```
hr_assistant_agent/
├── app.py                   # Main Streamlit application
├── hr_agent.py              # Agent logic and policy search
├── policies.py              # HR policies database
├── requirements.txt         # Python dependencies
├── .gitignore              # Git ignore file
├── .env                    # API keys (not in repo)
└── README.md               # This file
```

## How It Works

### Architecture Flow

```
User Question
    ↓
Streamlit UI Input
    ↓
HR Agent Logic
    ↓
Search Policies Database
    ↓
Find Relevant Policies
    ↓
Generate Response
    ↓
Display to User
```

### Key Components

1. **app.py** - Streamlit interface that handles user input and displays responses
2. **hr_agent.py** - Contains HRAgent class that:
   - Searches through policies
   - Matches keywords from questions
   - Generates intelligent responses
3. **policies.py** - Database of company policies stored as Python dictionary

## Limitations

- Responses are based on predefined policies only
- Limited to keyword matching (no advanced NLP yet)
- Requires manual policy updates
- No persistent chat history (resets on refresh)

## Potential Improvements

1. **Database Integration** - Store policies in Firebase/Supabase
2. **Authentication** - Add user login system
3. **Chat History** - Save conversations over time
4. **Advanced NLP** - Implement semantic search
5. **Export** - Generate PDF reports of conversations
6. **Multi-language** - Support multiple languages
7. **Integration** - Connect with HR software (Workday, BambooHR)
8. **API Endpoint** - Create REST API for external systems
9. **User Analytics** - Track popular questions
10. **Mobile App** - Create mobile version

## Deployment

### Deploy to Streamlit Cloud (FREE)

1. Push code to GitHub
2. Go to `share.streamlit.io`
3. Sign in with GitHub
4. Click "New App"
5. Select your repository
6. Set main file to `app.py`
7. Click Deploy!

Your app gets a public URL like: `https://hr-assistant-xyz.streamlit.app`

## License

MIT License - Open for anyone to use and modify

## Author

Jyothi SHREE D - 2025

## Support

For questions or issues:
1. Check the project structure and setup instructions
2. Verify all dependencies are installed
3. Ensure streamlit runs correctly
4. Check Streamlit documentation: https://docs.streamlit.io

## Project Links

- 🔗 GitHub: https://github.com/Jyothi82178/hr_assistant_agent.git
- 🎯 Challenge: 48-Hour AI Agent Development Challenge by Rooman Technologies

---

**Last Updated**: November 29, 2025
**Status**: ✅ Submitted for Challenge Evaluation
