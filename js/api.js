const API = {
  async request(path, options = {}) { const res = await fetch(`/api${path}`, { headers: { 'Content-Type': 'application/json' }, ...options }); if (!res.ok) throw new Error((await res.json().catch(() => ({}))).error || `Request failed (${res.status})`); return res.json(); },
  words: () => API.request('/words'),
  check: words => API.request('/check', { method: 'POST', body: JSON.stringify({ words }) }),
  add: word => API.request('/words', { method: 'POST', body: JSON.stringify({ word }) }),
  stats: () => API.request('/stats'),
  health: () => API.request('/health')
};
