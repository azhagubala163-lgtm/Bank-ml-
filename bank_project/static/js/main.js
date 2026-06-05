/* BankSight AI — main.js */

const form = document.getElementById('predictForm');
const btn  = document.getElementById('predictBtn');

form.addEventListener('submit', async (e) => {
  e.preventDefault();

  // Collect form data
  const fd = new FormData(form);
  const payload = Object.fromEntries(fd.entries());

  // Loading state
  btn.classList.add('loading');
  btn.disabled = true;

  try {
    const res = await fetch('/predict', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    });

    if (!res.ok) throw new Error('Server error');
    const data = await res.json();
    if (data.error) throw new Error(data.error);

    displayResult(data);
  } catch (err) {
    showError(err.message);
  } finally {
    btn.classList.remove('loading');
    btn.disabled = false;
  }
});

function displayResult(data) {
  const panel   = document.getElementById('resultPanel');
  const tag     = document.getElementById('resultTag');
  const verdict = document.getElementById('resultVerdict');
  const vIcon   = document.getElementById('verdictIcon');
  const vText   = document.getElementById('verdictText');
  const yesBar  = document.getElementById('yesBar');
  const noBar   = document.getElementById('noBar');
  const yesVal  = document.getElementById('yesVal');
  const noVal   = document.getElementById('noVal');
  const confVal = document.getElementById('confValue');
  const confPct = document.getElementById('confPct');
  const confCircle = document.getElementById('confCircle');
  const note    = document.getElementById('resultNote');

  const isYes = data.prediction === 1;

  // Tag
  tag.textContent = isYes ? 'SUBSCRIBE' : 'NO SUBSCRIBE';
  tag.className = 'result-tag ' + (isYes ? 'yes' : 'no');

  // Verdict
  verdict.className = 'result-verdict ' + (isYes ? 'yes' : 'no');
  vIcon.textContent  = isYes ? '✓' : '✗';
  vText.textContent  = data.label;

  // Probability bars — animate after brief delay
  setTimeout(() => {
    yesBar.style.width = data.yes_probability + '%';
    noBar.style.width  = data.no_probability  + '%';
  }, 100);

  yesVal.textContent = data.yes_probability + '%';
  noVal.textContent  = data.no_probability  + '%';

  // Confidence ring
  confVal.textContent = data.confidence + '%';
  confPct.textContent = data.confidence + '%';

  const circumference = 2 * Math.PI * 34; // 213.6
  const offset = circumference - (data.confidence / 100) * circumference;
  setTimeout(() => {
    confCircle.style.transition = 'stroke-dashoffset 0.9s cubic-bezier(0.4,0,0.2,1)';
    confCircle.style.strokeDashoffset = offset;
    confCircle.style.stroke = isYes ? '#2d6a4f' : '#9b2226';
  }, 150);

  // Note
  note.style.display = 'block';
  note.textContent = isYes
    ? '⚡ This client shows strong signals of term deposit subscription based on the model\'s analysis of their profile.'
    : '📋 Based on the provided data, this client is unlikely to subscribe. Consider different engagement strategies.';

  // Scroll result into view on mobile
  if (window.innerWidth <= 1024) {
    panel.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
}

function showError(msg) {
  const vText = document.getElementById('verdictText');
  const verdict = document.getElementById('resultVerdict');
  verdict.className = 'result-verdict no';
  document.getElementById('verdictIcon').textContent = '⚠';
  vText.textContent = 'Error: ' + msg;
}

// Animate insight bars on scroll
const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.querySelectorAll('.insight-bar').forEach(bar => {
        const target = bar.style.width;
        bar.style.width = '0%';
        setTimeout(() => { bar.style.width = target; }, 50);
      });
      observer.unobserve(entry.target);
    }
  });
}, { threshold: 0.2 });

document.querySelectorAll('.insights-grid').forEach(el => observer.observe(el));

// Smooth active nav link
window.addEventListener('scroll', () => {
  const sections = ['predictor', 'model', 'insights'];
  const scrollY  = window.scrollY + 100;

  sections.forEach(id => {
    const el  = document.getElementById(id);
    const link = document.querySelector(`.nav-links a[href="#${id}"]`);
    if (!el || !link) return;
    if (scrollY >= el.offsetTop && scrollY < el.offsetTop + el.offsetHeight) {
      link.style.color = 'var(--ink)';
      link.style.background = 'var(--cream-dark)';
    } else {
      link.style.color = '';
      link.style.background = '';
    }
  });
});
