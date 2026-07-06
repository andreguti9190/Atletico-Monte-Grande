// ── Hamburger toggle ──
const hamburger  = document.getElementById('hamburger');
const mobileMenu = document.getElementById('mobileMenu');

hamburger.addEventListener('click', () => {
  hamburger.classList.toggle('open');
  mobileMenu.classList.toggle('open');
});

function closeMobile() {
  hamburger.classList.remove('open');
  mobileMenu.classList.remove('open');
}

// ── Active nav link on scroll ──
const sections = document.querySelectorAll('section[id], div[id]');
const navLinks  = document.querySelectorAll('nav a');

const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      navLinks.forEach(link => {
        link.classList.remove('active');
        if (link.getAttribute('href') === '#' + entry.target.id) {
          link.classList.add('active');
        }
      });
    }
  });
}, { threshold: 0.4 });

sections.forEach(s => observer.observe(s));

// ── Mouse glow (solo en dispositivos con puntero físico) ──
if (window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
  const glow = document.getElementById('mouse-glow');
  let glowActive = false;
  let scrollTimer = null;

  document.addEventListener('mousemove', (e) => {
    glow.style.left = e.clientX + 'px';
    glow.style.top  = e.clientY + 'px';
    if (!glowActive) {
      glowActive = true;
    }
    glow.style.opacity = '1';
  });

  window.addEventListener('scroll', () => {
    glow.style.opacity = '0';
    clearTimeout(scrollTimer);
    scrollTimer = setTimeout(() => {
      if (glowActive) glow.style.opacity = '1';
    }, 300);
  });
}