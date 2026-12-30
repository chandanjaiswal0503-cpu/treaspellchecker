# Spell Checker using Trie Data Structure

## Run the application

From this directory, install the locked dependencies and start the app:

```bash
npm ci
npm start
```

Then open [http://localhost:3000](http://localhost:3000). The Express server hosts the
frontend and provides the `/api` endpoints. MongoDB is optional: when it is
unavailable, dictionary words and usage counts are stored under `data/` as JSON,
so the checker and API still work without a database service. Set `MONGODB_URI`
in `.env` to enable the MongoDB connection.

A modern, full-stack spell checker web application demonstrating the **Trie (Prefix Tree)** data structure with a **MongoDB** backend. Built for college mini project demonstrations and viva presentations.

![Tech Stack](https://img.shields.io/badge/HTML-CSS-JavaScript-blue)
![Trie](https://img.shields.io/badge/DSA-Trie-green)
![MongoDB](https://img.shields.io/badge/Database-MongoDB-brightgreen)

## Features

- **Word Spell Checker** — Check individual words with instant correct/incorrect feedback
- **Sentence Spell Checker** — Highlight wrong words, show suggestions, display corrected sentence
- **Trie Visualizer** — Interactive DSA showcase with character traversal path and algorithm trace
- **Smart Suggestions** — Prefix matching + Levenshtein edit distance
- **MongoDB Backend** — Dictionary words and usage stats persisted in database
- **Modern UI** — Glassmorphism design, smooth animations, fully responsive

## Project Structure

```
├── index.html              # Landing / Home page
├── spell-checker.html      # Word & Sentence checker
├── trie-visualizer.html    # Trie DSA visualization
├── about.html              # Project documentation
├── css/style.css           # Modern UI styles
├── js/
│   ├── trie.js             # Browser Trie data structure (insert, search, suggest)
│   ├── dictionary.js       # Default word list (800+ words)
│   ├── api.js              # MongoDB API client
│   ├── app.js              # Main application logic
│   └── visualizer.js       # Trie visualizer logic
├── trie.py                 # Python Trie algorithm implementation
├── tests/test_trie.py      # Python unit tests for Trie
├── server/
│   ├── server.js           # Express + MongoDB server
│   └── models/             # Mongoose models
├── package.json
└── .env.example
```

## Trie Operations

| Operation | Time Complexity | Description |
|-----------|----------------|-------------|
| `insert(word)` | O(n) | Add word to Trie |
| `search(word)` | O(n) | Check if word exists |
| `startsWith(prefix)` | O(m) | Prefix existence check |
| `suggestWords(prefix)` | O(m + k) | Get word suggestions |

## Python Trie Implementation

The Trie algorithm is also implemented in Python in `trie.py`. It mirrors the
JavaScript behavior with `insert`, `insert_many`, `search`, `starts_with`,
`suggest_words`, `get_suggestions`, and visualization helpers.

Run the Python demo:

```bash
python trie.py
```

Run the Python tests:

```bash
python -m unittest tests/test_trie.py
```

## Setup & Installation

### Prerequisites

- [Node.js](https://nodejs.org/) (v16+)
- [MongoDB](https://www.mongodb.com/try/download/community) (local) OR [MongoDB Atlas](https://www.mongodb.com/atlas) (cloud, free tier)

### 1. Install Dependencies

```bash
npm install
```

### 2. Configure Environment

```bash
copy .env.example .env
```

Edit `.env` with your MongoDB connection string:

```env
MONGODB_URI=mongodb://localhost:27017/trie_spell_checker
PORT=3000
```

### 3. Start MongoDB

**Local MongoDB:**
```bash
# Windows — start MongoDB service
net start MongoDB

# Or run mongod directly
mongod --dbpath C:\data\db
```

**MongoDB Atlas:** Use your Atlas connection string in `.env`

### 4. Start the Server

```bash
npm start
```

Open **http://localhost:3000** in your browser.

The server auto-seeds the database with 800+ dictionary words on first run.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/words` | Fetch all dictionary words |
| POST | `/api/words` | Add a new word |
| POST | `/api/check` | Log a spell check |
| GET | `/api/stats` | Get usage statistics |
| POST | `/api/seed` | Seed database with dictionary |
| GET | `/api/health` | Health check |

## Usage Examples

### Word Check
- Enter `apple` → ✅ Correct Spelling
- Enter `appl` → ❌ Incorrect → Suggestions: apple, apply, application

### Sentence Check
```
Input:  "The trie data strcture is very efficent for spell cheking."
Output: Highlights: strcture, efficent, cheking
        Suggestions shown for each wrong word
        Corrected: "The trie data structure is very efficient for spell spelling."
```

## Viva / Presentation Points

1. **Why Trie over Array/HashMap?** — Trie enables O(n) prefix search regardless of dictionary size; ideal for autocomplete and spell checking
2. **Space Complexity** — O(ALPHABET_SIZE × N × M) where N = number of words, M = average length
3. **Real-world use** — Used in Google search autocomplete, phone contacts, IP routing
4. **MongoDB role** — Persists dictionary and tracks usage stats; Trie built in-memory for fast lookups
5. **Fallback** — If MongoDB is unavailable, app uses local dictionary seamlessly

## Tech Stack

- **Frontend:** HTML5, CSS3, JavaScript (ES6+)
- **DSA:** Trie (Prefix Tree) with insert, search, startsWith, suggestWords
- **Backend:** Node.js, Express.js
- **Database:** MongoDB with Mongoose ODM
- **Design:** Glassmorphism, CSS Grid, Intersection Observer animations

## License

MIT — Free for educational use.
