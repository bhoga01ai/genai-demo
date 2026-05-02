(() => {
  const form = document.getElementById('promptForm');
  const promptEl = document.getElementById('prompt');
  const submitBtn = document.getElementById('submitBtn');
  const clearBtn = document.getElementById('clearBtn');
  const statusEl = document.getElementById('status');
  const loadingEl = document.getElementById('loading');
  const responseBox = document.getElementById('responseBox');
  const copyBtn = document.getElementById('copyBtn');
  const charCounter = document.getElementById('charCounter');
  const sampleChips = Array.from(document.querySelectorAll('.sample-chip'));

  const API_URL = 'http://localhost:8006/gemini/';

  function setStatus(text, kind = 'normal') {
    statusEl.textContent = text;
    statusEl.className = `status${kind === 'error' ? ' error' : kind === 'success' ? ' success' : ''}`;
  }

  function setLoading(isLoading) {
    loadingEl.style.display = isLoading ? 'inline-block' : 'none';
    submitBtn.disabled = isLoading;
  }

  function updateCounter() {
    const len = (promptEl.value || '').length;
    charCounter.textContent = `${len} chars`;
  }

  function setPrompt(text) {
    promptEl.value = text;
    updateCounter();
    promptEl.focus();
  }

  async function callApi(prompt) {
    const payload = { text: prompt };
    const headers = { 'Content-Type': 'application/json' };

    const res = await fetch(API_URL, {
      method: 'POST',
      headers,
      body: JSON.stringify(payload),
      // mode: 'cors' // default in modern browsers; useful for clarity
    });

    if (!res.ok) {
      let detail = `${res.status} ${res.statusText}`;
      try {
        const data = await res.json();
        detail = JSON.stringify(data);
      } catch (_) {}
      throw new Error(`API error: ${detail}`);
    }
    return res.json();
  }

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const prompt = (promptEl.value || '').trim();
    if (!prompt) {
      setStatus('Please enter a prompt.', 'error');
      return;
    }

    setStatus('Sending…');
    setLoading(true);
    responseBox.textContent = 'Waiting for response…';

    const start = performance.now();
    try {
      const data = await callApi(prompt);
      const ms = Math.round(performance.now() - start);
      setStatus(`Success (${ms} ms)`, 'success');
      const text = typeof data?.ai_response === 'string' ? data.ai_response : JSON.stringify(data, null, 2);
      responseBox.textContent = text || 'Empty response.';
    } catch (err) {
      const msg = err?.message || 'Unknown error';
      setStatus(msg, 'error');
      responseBox.textContent = `Error: ${msg}\n\nPossible causes:\n- API not running on http://localhost:8006\n- CORS not enabled on the API\n- Network issues`;
    } finally {
      setLoading(false);
    }
  });

  promptEl.addEventListener('input', updateCounter);
  promptEl.addEventListener('change', updateCounter);
  updateCounter();

  clearBtn.addEventListener('click', () => {
    promptEl.value = '';
    updateCounter();
    setStatus('Cleared.');
  });

  copyBtn.addEventListener('click', async () => {
    const text = responseBox.textContent || '';
    try {
      await navigator.clipboard.writeText(text);
      setStatus('Copied response to clipboard.', 'success');
    } catch (_) {
      setStatus('Copy failed.', 'error');
    }
  });

  sampleChips.forEach((chip) => {
    chip.addEventListener('click', () => setPrompt(chip.textContent || ''));
  });
})();