# Google Forms Creation & Review System

A full-stack web application for creating, managing, and approving Google Forms surveys. The system allows users to create surveys from text input, review them in a draft state, approve them for publication, and receive email notifications upon approval.

## 📋 Table of Contents

- [Features](#features)
- [Architecture](#architecture)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage Guide](#usage-guide)
- [API Documentation](#api-documentation)
- [Question Formats](#question-formats)
- [Workflow](#workflow)
- [Testing](#testing)
- [Development](#development)
- [Troubleshooting](#troubleshooting)

## ✨ Features

### Core Functionality
- **Survey Creation**: Create surveys with multiple question types from simple text input
- **Draft Management**: Surveys start in draft status and can be reviewed before approval
- **Approval Workflow**: Approve surveys to change status from `draft` to `approved`
- **Google Forms Integration**: Automatic creation of Google Forms (with simulated fallback for development)
- **Email Notifications**: Automatic email notifications when surveys are approved (optional)
- **Survey Management**: List, view, and delete surveys through the UI or API

### Question Types Supported
- **Short Answer**: Single-line text input
- **Paragraph**: Multi-line text input
- **Multiple Choice**: Select one option from a list
- **Checkboxes**: Select multiple options from a list

### Technical Features
- RESTful API with OpenAPI/Swagger documentation
- SQLite database for data persistence
- CORS-enabled for cross-origin requests
- Real-time validation of question formats
- Error handling with user-friendly messages
- Hot module replacement for frontend development

## 🏗️ Architecture

### Components

```
┌─────────────────┐
│   Frontend      │
│  React + Vite   │  ← User Interface
│  Port: 5173     │
└────────┬────────┘
         │ HTTP/REST
         │
┌────────▼────────┐
│    Backend      │
│  FastAPI        │  ← API Server
│  Port: 8000     │
└────────┬────────┘
         │
    ┌────┴────┐
    │         │
┌───▼───┐  ┌─▼────┐
│SQLite │  │Email │  ← Data & Notifications
│  DB   │  │ SMTP │
└───────┘  └──────┘
```

### Project Structure

```
Aumne_1/
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py         # FastAPI application & routes
│   │   ├── models.py       # SQLAlchemy database models
│   │   ├── schemas.py      # Pydantic schemas for validation
│   │   ├── crud.py         # Database operations
│   │   ├── database.py     # Database connection & setup
│   │   ├── emailer.py      # Email notification service
│   │   └── google_integration.py  # Google Forms integration
│   ├── tests/
│   │   └── test_surveys.py # Test suite
│   └── requirements.txt    # Python dependencies
├── frontend/               # React frontend
│   ├── src/
│   │   ├── main.jsx       # React entry point
│   │   └── modules/
│   │       └── App.jsx    # Main application component
│   ├── package.json       # Node.js dependencies
│   └── vite.config.js     # Vite configuration
├── scripts/                # Utility scripts
│   ├── setup_and_run.sh   # Bash setup script
│   ├── setup_and_run.ps1  # PowerShell setup script
│   ├── generate_sdk.sh    # SDK generation (bash)
│   └── generate_sdk.ps1   # SDK generation (PowerShell)
└── README.md              # This file
```

## 📦 Prerequisites

Before installing, ensure you have:

- **Python 3.9+** - Check with `python --version`
- **Node.js 18+** - Check with `node --version`
- **npm** (comes with Node.js) - Check with `npm --version`
- **Git** (optional, for cloning repositories)

### Optional Dependencies
- **SMTP Server Access** - For email notifications (Gmail, Outlook, etc.)
- **Google Apps Script** - For actual Google Forms creation (development uses simulation)

## 🚀 Installation

### Method 1: One-Command Setup (Recommended)

#### For Linux/macOS (Bash):
```bash
bash scripts/setup_and_run.sh
```

#### For Windows (PowerShell):
```powershell
./scripts/setup_and_run.ps1
```

This script will:
1. Create a Python virtual environment
2. Install all backend dependencies
3. Install all frontend dependencies
4. Start both backend and frontend servers

### Method 2: Manual Setup

#### Backend Setup:
```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
# On Windows:
.venv\Scripts\activate
# On Linux/macOS:
source .venv/bin/activate

# Install dependencies
pip install -r backend/requirements.txt

# Run backend server
cd backend
export PYTHONPATH=$PWD  # Linux/macOS
# Or on Windows:
# set PYTHONPATH=%CD%
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

#### Frontend Setup:
```bash
cd frontend
npm install
npm run dev
```

### Access Points

After installation, access the application at:
- **Frontend UI**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **API Health Check**: http://localhost:8000/health

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the project root or set environment variables:

#### Google Forms Integration (Optional)
```bash
GOOGLE_APPS_SCRIPT_URL=https://script.google.com/macros/s/YOUR_SCRIPT_ID/exec
```
- If not set, the system uses simulated form IDs and URLs for development
- Your Apps Script should accept: `{ "title": "...", "questions": [...] }`
- And return: `{ "formId": "...", "editUrl": "..." }`

#### Email Configuration (Optional)
```bash
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your-email@gmail.com
SMTP_PASSWORD=your-app-password
SMTP_FROM=your-email@gmail.com
SMTP_TO=recipient@example.com
```

**Gmail Setup Notes:**
- Use an [App Password](https://support.google.com/accounts/answer/185833) instead of your regular password
- Enable "Less secure app access" or use OAuth2 for production

#### Database Configuration (Optional)
```bash
SURVEY_DB_PATH=./custom/path/survey.db
```
- Default location: `backend/survey.db`
- SQLite database is created automatically

### Setting Environment Variables

#### Windows (PowerShell):
```powershell
$env:GOOGLE_APPS_SCRIPT_URL="https://script.google.com/..."
$env:SMTP_HOST="smtp.gmail.com"
# ... etc
```

#### Linux/macOS (Bash):
```bash
export GOOGLE_APPS_SCRIPT_URL="https://script.google.com/..."
export SMTP_HOST="smtp.gmail.com"
# ... etc
```

Or create a `.env` file and use a package like `python-dotenv` to load it.

## 📖 Usage Guide

### Creating a Survey

1. **Open the Frontend**: Navigate to http://localhost:5173
2. **Enter Survey Title**: Type a descriptive title in the "Survey title" field
3. **Enter Questions**: Use the textarea to enter questions, one per line
4. **Click Create**: The survey will be created with status "draft"

### Question Format

Each question should be on a new line using the pipe (`|`) separator:

```
question_type|Question text|Options (if applicable)
```

#### Format Examples:

**Short Answer:**
```
short_answer|What is your name?
```

**Paragraph (Long Text):**
```
paragraph|Tell us about your experience with our product
```

**Multiple Choice:**
```
multiple_choice|How satisfied are you?|Very Satisfied;Satisfied;Neutral;Unsatisfied
```

**Checkboxes:**
```
checkboxes|Which features do you use?|Feature A;Feature B;Feature C;Feature D
```

### Complete Example

```
Customer Feedback Survey

short_answer|What is your name?
multiple_choice|How satisfied are you?|Very Satisfied;Satisfied;Neutral;Unsatisfied;Very Unsatisfied
paragraph|Please share any additional comments
checkboxes|Which features would you like to see?|Mobile App;Better UI;More Integrations;Faster Performance
```

### Managing Surveys

#### Viewing Surveys
- All surveys are displayed in a list below the creation form
- Surveys show: Title, Status (draft/approved), and Form URL (if available)

#### Approving Surveys
1. Find the survey you want to approve (must be in "draft" status)
2. Click the **"Approve"** button
3. Status changes to "approved"
4. Email notification is sent (if configured)

#### Deleting Surveys
1. Click the **"Delete"** button on any survey
2. Confirm the deletion
3. Survey is permanently removed

#### Opening Google Forms
- If a form URL is available, click **"Open Form"** link
- Opens the actual Google Form in a new tab

## 🔌 API Documentation

### Base URL
```
http://localhost:8000
```

### Endpoints

#### Health Check
```http
GET /health
```

**Response:**
```json
{
  "status": "ok"
}
```

#### Create Survey
```http
POST /surveys
Content-Type: application/json
```

**Request Body:**
```json
{
  "title": "Customer Feedback",
  "questions": [
    {
      "text": "What is your name?",
      "type": "short_answer",
      "options": null
    },
    {
      "text": "How satisfied are you?",
      "type": "multiple_choice",
      "options": ["Very Satisfied", "Satisfied", "Neutral", "Unsatisfied"]
    }
  ]
}
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "title": "Customer Feedback",
  "questions": [...],
  "status": "draft",
  "form_id": "abc123...",
  "form_url": "https://docs.google.com/forms/d/e/...",
  "created_at": "2025-11-07T12:00:00Z",
  "updated_at": "2025-11-07T12:00:00Z"
}
```

#### List Surveys
```http
GET /surveys
```

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "title": "Customer Feedback",
    "questions": [...],
    "status": "draft",
    ...
  }
]
```

#### Get Survey by ID
```http
GET /surveys/{survey_id}
```

**Response:** `200 OK` (survey object) or `404 Not Found`

#### Approve Survey
```http
POST /surveys/{survey_id}/approve
```

**Response:** `200 OK` (updated survey) or `400 Bad Request` (if already approved)

#### Delete Survey
```http
DELETE /surveys/{survey_id}
```

**Response:** `200 OK` (deleted survey) or `404 Not Found`

### Interactive API Documentation

Visit http://localhost:8000/docs for:
- Interactive Swagger UI
- Try out endpoints directly
- View request/response schemas
- Test API functionality

## 📝 Question Formats

### Supported Question Types

| Type | Description | Options Required | Example |
|------|-------------|------------------|---------|
| `short_answer` | Single-line text input | No | `short_answer\|What is your name?` |
| `paragraph` | Multi-line text input | No | `paragraph\|Tell us your thoughts` |
| `multiple_choice` | Select one option | Yes (min 2) | `multiple_choice\|Pick one\|A;B;C` |
| `checkboxes` | Select multiple options | Yes (min 2) | `checkboxes\|Select all\|Option 1;Option 2` |

### Validation Rules

- **Short Answer & Paragraph**: Cannot have options
- **Multiple Choice & Checkboxes**: Must have at least 2 options
- **Question Text**: 1-2000 characters
- **Survey Title**: 1-255 characters
- **At least one question** required per survey

### Format Syntax

```
TYPE|QUESTION_TEXT|OPTION1;OPTION2;OPTION3
```

- Use pipe (`|`) to separate type, text, and options
- Use semicolon (`;`) to separate multiple options
- Each question on a new line
- Leading/trailing whitespace is trimmed

## 🔄 Workflow

### Survey Lifecycle

```
1. CREATE
   ↓
   [Draft Status]
   ↓
2. REVIEW
   ↓
3. APPROVE
   ↓
   [Approved Status]
   ↓
4. EMAIL NOTIFICATION (if configured)
   ↓
5. GOOGLE FORM CREATED/ACCESSIBLE
```

### Typical Workflow

1. **User creates survey** with questions using the UI
2. **Survey saved** with status "draft"
3. **Admin reviews** the survey in the list
4. **Admin approves** the survey
5. **System sends email** notification (if SMTP configured)
6. **Google Form** is created/accessible via the form URL

## 🧪 Testing

### Running Tests

```bash
cd backend
pytest -q
```

### Test Coverage

The test suite includes:
- Survey creation and validation
- Question type validation
- Survey approval workflow
- Error handling for invalid data
- List and retrieval operations

### Manual Testing

1. **Create a survey** with various question types
2. **Test validation** by submitting invalid data
3. **Approve a survey** and verify status change
4. **Delete a survey** and verify removal
5. **Check email** notification (if configured)

## 💻 Development

### Backend Development

```bash
cd backend
export PYTHONPATH=$PWD
uvicorn app.main:app --reload
```

- Server auto-reloads on code changes
- API docs update automatically
- Database changes require migration or recreation

### Frontend Development

```bash
cd frontend
npm run dev
```

- Hot Module Replacement (HMR) enabled
- Changes reflect immediately in browser
- No page refresh needed

### Code Structure

#### Backend
- `main.py`: FastAPI routes and application setup
- `models.py`: SQLAlchemy database models
- `schemas.py`: Pydantic validation schemas
- `crud.py`: Database CRUD operations
- `database.py`: Database connection setup
- `emailer.py`: Email sending functionality
- `google_integration.py`: Google Forms API integration

#### Frontend
- `App.jsx`: Main React component with UI logic
- `main.jsx`: React entry point
- Uses Axios for API calls
- Simple state management with React hooks

### SDK Generation

Generate a Python SDK from the OpenAPI specification:

```bash
# Make sure backend is running
bash scripts/generate_sdk.sh
# or
./scripts/generate_sdk.ps1
```

SDK will be generated in `sdk/python/` directory.

## 🐛 Troubleshooting

### Common Issues

#### "Failed to create survey" Error

**Possible Causes:**
- Invalid question format
- Missing required fields
- Backend server not running
- Database connection issue

**Solutions:**
1. Check question format matches examples
2. Verify backend is running on port 8000
3. Check browser console for error messages
4. Verify database file permissions

#### Email Not Sending

**Possible Causes:**
- SMTP credentials not configured
- App password not used (Gmail)
- Firewall blocking SMTP port

**Solutions:**
1. Verify all SMTP environment variables are set
2. Use App Password for Gmail (not regular password)
3. Check SMTP port (587 for TLS, 465 for SSL)
4. Verify firewall allows SMTP connections

#### CORS Errors

**Solution:**
- Backend CORS is configured to allow all origins
- If issues persist, check browser console
- Verify backend is running and accessible

#### Database Locked Error

**Solution:**
- Close any other applications accessing the database
- Restart the backend server
- Check file permissions on `survey.db`

#### Port Already in Use

**Solution:**
- Backend: Change port in `uvicorn` command: `--port 8001`
- Frontend: Update `vite.config.js` port setting
- Kill process using the port:
  ```bash
  # Windows
  netstat -ano | findstr :8000
  taskkill /PID <PID> /F
  
  # Linux/macOS
  lsof -ti:8000 | xargs kill
  ```

### Debug Mode

#### Backend Logging
- Check terminal output for error messages
- FastAPI shows detailed error traces
- Database queries can be logged by SQLAlchemy

#### Frontend Debugging
- Open browser Developer Tools (F12)
- Check Console for JavaScript errors
- Check Network tab for API request/response
- Verify API_BASE URL is correct

## 📚 Additional Resources

### API Documentation
- Interactive docs: http://localhost:8000/docs
- OpenAPI JSON: http://localhost:8000/openapi.json

### Google Apps Script Template

```javascript
function doPost(e) {
  const data = JSON.parse(e.postData.contents);
  const { title, questions } = data;
  
  // Create Google Form
  const form = FormApp.create(title);
  
  // Add questions
  questions.forEach(q => {
    if (q.type === 'short_answer') {
      form.addTextItem().setTitle(q.text);
    } else if (q.type === 'paragraph') {
      form.addParagraphTextItem().setTitle(q.text);
    } else if (q.type === 'multiple_choice') {
      const item = form.addMultipleChoiceItem().setTitle(q.text);
      const choices = q.options.map(opt => item.createChoice(opt));
      item.setChoices(choices);
    } else if (q.type === 'checkboxes') {
      const item = form.addCheckboxItem().setTitle(q.text);
      const choices = q.options.map(opt => item.createChoice(opt));
      item.setChoices(choices);
    }
  });
  
  return ContentService.createTextOutput(JSON.stringify({
    formId: form.getId(),
    editUrl: form.getEditUrl()
  })).setMimeType(ContentService.MimeType.JSON);
}
```

## 📄 License

This project is provided as-is for educational and development purposes.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📞 Support

For issues or questions:
1. Check the Troubleshooting section
2. Review API documentation at `/docs`
3. Check browser console for errors
4. Verify environment variables are set correctly

---

**Happy Survey Creating! 🎉**
