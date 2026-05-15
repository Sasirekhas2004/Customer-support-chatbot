# 🧠 Customer Support Chatbot

An **AI-powered Customer Support Chatbot** designed for an **e-commerce platform**, built using **Python, FastAPI/Flask, SQLAlchemy, and Google Gemini (Generative AI)**.  
It integrates **Retrieval-Augmented Generation (RAG)**, **relational databases**, and **natural conversation flow** to provide intelligent, real-time customer assistance.

---

## 🚀 Features
- **Retrieval-Augmented Generation (RAG)** – Combines database retrieval and generative AI.
- **MySQL Database Integration** – Real-time data on users, orders, and tickets.
- **Generative AI (Gemini)** – Uses Google Gemini for conversational responses.
- **Escalation Handling** – Escalates complex issues to human support.
- **Scalable Design** – Ready for production and cloud deployment.

---

## 🧩 System Workflow
1. User interacts with chatbot via UI or API.  
2. Chatbot retrieves data from the MySQL database.  
3. If insufficient, Gemini AI generates a contextual response.  
4. If unresolved → escalates to human support or logs a ticket.

---

## 🗄️ Database Schema
| Table | Description | Columns |
|-------|--------------|----------|
| users | Customer details | user_id, name, email |
| orders | Orders and statuses | order_id, user_id, status, items, date |
| tickets | Support tickets | ticket_id, user_id, issue_description, date |

---

## ⚙️ Tech Stack
| Component | Technology |
|------------|-------------|
| Language | Python |
| Framework | Flask / FastAPI |
| ORM | SQLAlchemy |
| Database | MySQL |
| AI Model | Google Gemini API |
| NLP / RAG | Transformers / LangChain (optional) |

---

## 📦 Setup Instructions

### 1️⃣ Clone Repository
```bash
git clone https://github.com/yourusername/customer-support-chatbot.git
cd customer-support-chatbot
```

### 2️⃣ Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate   # Windows
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Configure Environment Variables
Create a `.env` file:
```bash
APP_NAME=CustomerSupportChatbot
APP_ENV=development
SECRET_KEY=mysecretkey123

DB_USER=root
DB_PASSWORD=yourpassword
DB_HOST=localhost
DB_PORT=3306
DB_NAME=chatbot_db
DATABASE_URL=mysql+pymysql://${DB_USER}:${DB_PASSWORD}@${DB_HOST}:${DB_PORT}/${DB_NAME}

GEMINI_API_KEY=AIzaSyAEXAMPLEYOURKEYHERE
```

### 5️⃣ Initialize Database
```bash
python
>>> from database import Base, engine
>>> Base.metadata.create_all(bind=engine)
```

### 6️⃣ Run the Application
```bash
python app.py
```
or if FastAPI:
```bash
uvicorn main:app --reload
```

---

## 💬 Example Conversation
**User:** “Where is my order?”  
**Bot:** “Please provide your order ID.”  
**User:** “12345”  
**Bot:** “Your order #12345 is on its way and will arrive within 3 days!”

**User:** “How do I return an item?”  
**Bot:** “You can visit the Returns page here: [link]. Would you like me to guide you through it?”

---

## 🧠 RAG + Generative Flow
1. Retrieve data (DB + Knowledge Base)  
2. Generate AI-based responses (Gemini)  
3. Escalate unresolved issues to human support

---

## 🧰 Future Enhancements
- Voice and multimodal input (text + image + voice)
- LangChain integration for enhanced retrieval
- Sentiment-based escalation logic
- Multi-agent handling for order, refund, and product queries

---

## 👩‍💻 Author
**Dharshini R.**  
AI & Data Science Student | Machine Learning Enthusiast  
✨ Building intelligent AI-driven customer support solutions.
