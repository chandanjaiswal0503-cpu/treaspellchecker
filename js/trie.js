class TrieNode { constructor() { this.children = Object.create(null); this.end = false; } }
class Trie {
  constructor(words = []) { this.root = new TrieNode(); this.size = 0; words.forEach(w => this.insert(w)); }
  insert(word) { const w = String(word).toLowerCase(); if (!w) return false; let n = this.root; for (const c of w) n = n.children[c] || (n.children[c] = new TrieNode()); if (n.end) return false; n.end = true; this.size++; return true; }
  search(word) { let n = this.root; for (const c of String(word).toLowerCase()) { n = n.children[c]; if (!n) return false; } return n.end; }
  startsWith(prefix) { let n = this.root; for (const c of String(prefix).toLowerCase()) { n = n.children[c]; if (!n) return false; } return true; }
  suggestWords(prefix, limit = 8) { let n = this.root; prefix = String(prefix).toLowerCase(); for (const c of prefix) { n = n.children[c]; if (!n) return []; } const out = []; const walk = (node, text) => { if (out.length >= limit) return; if (node.end) out.push(text); Object.keys(node.children).sort().forEach(c => walk(node.children[c], text + c)); }; walk(n, prefix); return out; }
  getSuggestions(word, limit = 5) { const w = String(word).toLowerCase(); const prefix = this.suggestWords(w.slice(0, Math.max(1, Math.min(w.length, Math.ceil(w.length / 2)))), 40); const dist = (a,b) => { let row = Array.from({length:b.length+1},(_,i)=>i); for(let i=1;i<=a.length;i++){const next=[i];for(let j=1;j<=b.length;j++)next[j]=Math.min(next[j-1]+1,row[j]+1,row[j-1]+(a[i-1]===b[j-1]?0:1));row=next;}return row[b.length]; }; return [...new Set(prefix.concat(this.suggestWords(w.slice(0,1),80)))].map(x=>[x,dist(w,x)]).filter(x=>x[1]<=Math.max(2,Math.floor(w.length/2))).sort((a,b)=>a[1]-b[1]||a[0].localeCompare(b[0])).slice(0,limit).map(x=>x[0]); }
}
if (typeof window !== 'undefined') window.Trie = Trie;
