# Todo App - FARM Stack

A modern, interactive todo application built with the FARM stack (FastAPI, React, MongoDB) and styled with Tailwind CSS.

## Features

- ✅ Create, read, update, and delete todos
- ✅ Mark todos as complete/incomplete
- ✅ Add descriptions to todos
- ✅ Modern, responsive UI with Tailwind CSS
- ✅ Real-time updates
- ✅ Interactive todo management
- ✅ Organized by pending/completed status

## Tech Stack

- **Backend**: FastAPI (Python)
- **Frontend**: React 18
- **Database**: MongoDB
- **Styling**: Tailwind CSS
- **HTTP Client**: Axios

## Prerequisites

- Python 3.8+
- Node.js 16+
- MongoDB (local or cloud)

## Setup Instructions

### 1. Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:
   - Windows:
     ```bash
     venv\\Scripts\\activate
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. Install dependencies:
   ```bash
   pip install -r ../requirements.txt
   ```

5. Start MongoDB (if running locally):
   ```bash
   mongod
   ```

6. Run the FastAPI server:
   ```bash
   python main.py
   ```

The API will be available at `http://localhost:8000`

### 2. Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm start
   ```

The React app will be available at `http://localhost:3000`

## API Endpoints

- `GET /` - Health check
- `GET /todos` - Get all todos
- `POST /todos` - Create a new todo
- `GET /todos/{id}` - Get a specific todo
- `PUT /todos/{id}` - Update a todo
- `DELETE /todos/{id}` - Delete a todo

## Project Structure

```
todoApp/
├── backend/
│   ├── main.py          # FastAPI application
│   ├── config.py        # Configuration settings
│   └── requirements.txt # Python dependencies
├── frontend/
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── components/
│   │   │   ├── TodoForm.js    # Todo creation/editing form
│   │   │   ├── TodoItem.js    # Individual todo component
│   │   │   └── TodoList.js    # Todo list container
│   │   ├── services/
│   │   │   └── api.js         # API service layer
│   │   ├── App.js             # Main React component
│   │   ├── index.js           # React entry point
│   │   └── index.css          # Global styles with Tailwind
│   ├── package.json
│   ├── tailwind.config.js
│   └── postcss.config.js
└── README.md
```

## Usage

1. Start both the backend and frontend servers
2. Open your browser to `http://localhost:3000`
3. Add new todos using the "Add New Todo" button
4. Mark todos as complete by checking the checkbox
5. Edit todos by clicking the edit icon
6. Delete todos by clicking the delete icon

## Environment Variables

Create a `.env` file in the backend directory with:
```
MONGODB_URL=mongodb://localhost:27017
```

## Development

- The backend uses FastAPI with automatic API documentation at `http://localhost:8000/docs`
- The frontend uses React with hot reloading
- Tailwind CSS is configured for utility-first styling
- MongoDB is used for data persistence

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.
