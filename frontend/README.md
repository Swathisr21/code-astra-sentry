# Code Astra Sentry - Frontend

A React-based frontend for Code Astra Sentry, an AI-powered Python code analyzer and fixer.

## Features

- Real-time Python code analysis
- Syntax error detection
- Undefined variable detection
- Auto-fix suggestions
- Analysis history

## Getting Started

### Prerequisites

- Node.js (v14 or higher)
- npm or yarn

### Installation

```bash
npm install
```

### Running the Development Server

```bash
npm start
```

The app will open at `http://localhost:3000`

### Building for Production

```bash
npm run build
```

## Backend Connection

The frontend connects to the backend API at `http://127.0.0.1:8000/api/`. Make sure the backend server is running before using the application.

## Available Scripts

- `npm start` - Start development server
- `npm run build` - Build for production
- `npm test` - Run tests
- `npm run eject` - Eject from Create React App (one-way operation)

## Project Structure

```
src/
├── App.js          # Main application component
├── App.css         # Application styles
├── index.js        # Entry point
└── index.css       # Global styles