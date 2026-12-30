const express = require('express');
const cors = require('cors');
const path = require('path');
const fs = require('fs');
const mongoose = require('mongoose');
require('dotenv').config();

const app = express();
const port = Number(process.env.PORT || 3000);
const dataDir = path.join(__dirname, '..', 'data');
const wordsFile = path.join(dataDir, 'words.json');
const statsFile = path.join(dataDir, 'stats.json');
const initialWords = require('../js/dictionary');
app.use(cors());
app.use(express.json({ limit: '32kb' }));
app.use(express.static(path.join(__dirname, '..')));

let words = new Set(initialWords.map(w => String(w).toLowerCase()));
let checks = 0;
let dbConnected = false;
try {
  fs.mkdirSync(dataDir, { recursive: true });
  if (fs.existsSync(wordsFile)) JSON.parse(fs.readFileSync(wordsFile, 'utf8')).forEach(w => words.add(w));
  else fs.writeFileSync(wordsFile, JSON.stringify([...words], null, 2));
  if (fs.existsSync(statsFile)) checks = Number(JSON.parse(fs.readFileSync(statsFile, 'utf8')).checks || 0);
} catch (err) { console.error('Local data store could not be loaded:', err.message); }

if (process.env.MONGODB_URI) {
  mongoose.connect(process.env.MONGODB_URI, { serverSelectionTimeoutMS: 2500 })
    .then(() => { dbConnected = true; console.log('MongoDB connected; local JSON remains available as fallback.'); })
    .catch(err => console.log(`MongoDB unavailable (${err.message}); using persistent local JSON storage.`));
}
function persistWords() { fs.writeFileSync(wordsFile, JSON.stringify([...words].sort(), null, 2)); }
function persistStats() { fs.writeFileSync(statsFile, JSON.stringify({ checks }, null, 2)); }

app.get('/api/health', (_req, res) => res.json({ ok: true, database: dbConnected ? 'mongodb' : 'local-json', words: words.size }));
app.get('/api/words', (_req, res) => res.json({ words: [...words].sort(), count: words.size }));
app.post('/api/words', (req, res) => {
  const word = String(req.body?.word || '').trim().toLowerCase();
  if (!/^[a-z][a-z'-]{0,49}$/.test(word)) return res.status(400).json({ error: 'Enter a valid word (letters, apostrophe, or hyphen).' });
  const added = !words.has(word); words.add(word); if (added) persistWords();
  res.status(added ? 201 : 200).json({ word, added, count: words.size });
});
app.post('/api/check', (req, res) => {
  const input = Array.isArray(req.body?.words) ? req.body.words : [req.body?.word];
  const checked = input.map(w => String(w || '').toLowerCase()).filter(Boolean);
  checks += checked.length; persistStats();
  res.json({ results: checked.map(word => ({ word, correct: words.has(word) })), checks });
});
app.get('/api/stats', (_req, res) => res.json({ wordCount: words.size, checks }));
app.post('/api/seed', (_req, res) => { initialWords.forEach(w => words.add(w.toLowerCase())); persistWords(); res.json({ message: 'Dictionary seeded', count: words.size }); });
app.get('*', (req, res, next) => {
  if (req.path.startsWith('/api/')) return next();
  res.sendFile(path.join(__dirname, '..', 'index.html'));
});
app.listen(port, () => console.log(`TrieSpell ready at http://localhost:${port}`));
