// =============================================
//   PGCMuridke.com — Main Script (script.js)
// =============================================
 
// ── 1. MOBILE HAMBURGER MENU ──────────────────
const hamburger  = document.getElementById('hamburger');
const mobileMenu = document.getElementById('mobileMenu');
 
if (hamburger) {
  hamburger.addEventListener('click', () => {
    hamburger.classList.toggle('open');
    mobileMenu.classList.toggle('open');
  });
  mobileMenu.querySelectorAll('a').forEach(link => {
    link.addEventListener('click', () => {
      hamburger.classList.remove('open');
      mobileMenu.classList.remove('open');
    });
  });
}
 
// ── 2. SMOOTH ACTIVE NAV HIGHLIGHT ───────────────
const sections = document.querySelectorAll('section[id]');
const navLinks = document.querySelectorAll('.nav-links a');
 
function setActiveNav() {
  let current = '';
  sections.forEach(sec => {
    const top = sec.offsetTop - 90;
    if (window.scrollY >= top) current = sec.getAttribute('id');
  });
  navLinks.forEach(a => {
    a.style.color = '';
    if (a.getAttribute('href') === '#' + current) {
      a.style.color = 'var(--gold)';
    }
  });
}
window.addEventListener('scroll', setActiveNav);
 
// ── 3. SCROLL REVEAL ANIMATION ───────────────────
const revealEls = document.querySelectorAll('.reveal');
const revealObserver = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.classList.add('visible');
      revealObserver.unobserve(entry.target);
    }
  });
}, { threshold: 0.15 });
revealEls.forEach(el => revealObserver.observe(el));
 
// ── 4. ANIMATED STAT COUNTERS ────────────────────
function animateCounter(el, target, suffix) {
  let start = 0;
  const step = Math.ceil(target / 60);
  const timer = setInterval(() => {
    start += step;
    if (start >= target) {
      el.textContent = target + suffix;
      clearInterval(timer);
    } else {
      el.textContent = start + suffix;
    }
  }, 25);
}
 
const statsObserver = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      const nums = entry.target.querySelectorAll('.stat-number[data-target]');
      nums.forEach(num => {
        const target = parseInt(num.dataset.target);
        const suffix = num.dataset.suffix || '';
        animateCounter(num, target, suffix);
      });
      statsObserver.unobserve(entry.target);
    }
  });
}, { threshold: 0.5 });
 
const statsBand = document.querySelector('.stats-band');
if (statsBand) statsObserver.observe(statsBand);
 
// ── 5. CONTACT FORM — FLASK BACKEND CONNECTED ────
const form  = document.getElementById('contactForm');
const toast = document.getElementById('toast');
 
if (form) {
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
 
    const name    = form.querySelector('input[name="name"]').value.trim();
    const email   = form.querySelector('input[name="email"]').value.trim();
    const program = form.querySelector('input[name="program"]').value.trim();
    const message = form.querySelector('textarea[name="message"]').value.trim();
 
    if (!name || !email || !message) {
      showToast('❌ Name, email aur message zaroori hain!', true);
      return;
    }
 
    try {
      const response = await fetch('/submit', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ name, email, program, message })
      });
 
      const result = await response.json();
 
      if (result.success) {
        showToast('✅ Message sent! We\'ll get back to you soon.');
        form.reset();
      } else {
        showToast('❌ Error: ' + result.error, true);
      }
    } catch (err) {
      showToast('❌ Server se connection nahi ho raha!', true);
    }
  });
}
 
function showToast(message, isError = false) {
  toast.textContent = message;
  toast.style.borderLeftColor = isError ? '#e05c5c' : 'var(--gold)';
  toast.classList.add('show');
  setTimeout(() => toast.classList.remove('show'), 3500);
}
 
// ── 6. BACK TO TOP ───────────────────────────────
const scrollHint = document.querySelector('.scroll-hint');
if (scrollHint) {
  scrollHint.addEventListener('click', () => {
    document.querySelector('#why') && document.querySelector('#why').scrollIntoView({ behavior: 'smooth' });
  });
  scrollHint.style.cursor = 'pointer';
}
 
// ── 7. NAV BACKGROUND OPACITY ON SCROLL ──────────
const nav = document.querySelector('nav');
if (nav) {
  window.addEventListener('scroll', () => {
    nav.style.background = window.scrollY > 50
      ? 'rgba(14, 41, 24, 1)'
      : 'rgba(14, 41, 24, 0.96)';
  });
}