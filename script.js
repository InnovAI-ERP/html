// ============================================================
// INNOVAI CR — Advanced Interactive Features & 3D Tilt Layer
// Extension layer applied on top of the built React SPA
// ============================================================

(function() {
  'use strict';

  // ------------------------------------------------------------------
  // 1. Hide "Empresas Atendidas" Section
  // ------------------------------------------------------------------
  function hideStatsSection() {
    document.querySelectorAll('section').forEach(section => {
      if (
        section.textContent.includes('Empresas Atendidas') || 
        section.textContent.includes('Empresas atendidas') ||
        section.textContent.includes('Usuarios Activos')
      ) {
        section.style.display = 'none';
        section.style.opacity = '0';
        section.style.height = '0';
        section.style.padding = '0';
        section.style.margin = '0';
        section.style.pointerEvents = 'none';
      }
    });
  }

  // ------------------------------------------------------------------
  // 2. Relocate "100% Costarricense 🇨🇷" Badge to the Bottom
  // ------------------------------------------------------------------
  function relocateCostaRicaBadge() {
    // Find any top-level or hero badge containing "100% Costarricense"
    document.querySelectorAll('*').forEach(el => {
      if (
        el.childNodes.length === 1 && 
        el.textContent.trim().includes('100% Costarricense') &&
        !el.closest('.cr-badge-footer') // Prevent targeting our own new badge
      ) {
        // Hide the original one from the top
        el.style.display = 'none';
        el.style.opacity = '0';
        el.style.visibility = 'hidden';
      }
    });

    // Create the bottom badge if it doesn't exist yet
    if (!document.querySelector('.cr-badge-footer')) {
      const footer = document.querySelector('footer');
      if (footer) {
        const bottomContainer = document.createElement('div');
        bottomContainer.className = 'cr-badge-footer';
        bottomContainer.innerHTML = `
          <div class="cr-badge-footer-pill">
            <span>100% Costarricense 🇨🇷</span>
          </div>
        `;
        // Insert right before the footer
        footer.parentNode.insertBefore(bottomContainer, footer);
      }
    }
  }

  // ------------------------------------------------------------------
  // 3. Reveal on Scroll (IntersectionObserver)
  // ------------------------------------------------------------------
  function initReveal() {
    const revealObserver = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('visible');
          revealObserver.unobserve(entry.target);
        }
      });
    }, { threshold: 0.1, rootMargin: '0px 0px -20px 0px' });

    document.querySelectorAll('.reveal').forEach(el => revealObserver.observe(el));
  }

  // ------------------------------------------------------------------
  // 4. Auto-assign 'reveal' Class to Main Sections (with staggered delays)
  // ------------------------------------------------------------------
  function autoReveal() {
    const selectors = [
      'section',
      'footer',
      '[class*="card"]',
      '[class*="glass"]',
      'h1',
      'h2',
      'p'
    ];

    const seen = new Set();
    let delayIndex = 0;

    selectors.forEach(sel => {
      document.querySelectorAll(sel).forEach(el => {
        // Skip header and nav elements to keep them static and responsive
        if (el.closest('header') || el.closest('nav')) return;
        
        if (seen.has(el)) return;
        seen.add(el);

        if (el.classList.contains('reveal')) return;
        const rect = el.getBoundingClientRect();
        if (rect.width < 20 || rect.height < 20) return;

        el.classList.add('reveal');
        const delay = Math.min(6, Math.floor(delayIndex % 7));
        if (delay > 0) el.classList.add(`reveal-delay-${delay}`);
        delayIndex++;
      });
    });
  }

  // ------------------------------------------------------------------
  // 5. Parallax scroll effect for space decor blobs
  // ------------------------------------------------------------------
  function initParallax() {
    const parallaxElements = document.querySelectorAll(
      '[class*="blur-"], [class*="blob"], [class*="bg-gradient"], .parallax-bg'
    );
    if (!parallaxElements.length) return;

    let ticking = false;
    window.addEventListener('scroll', () => {
      if (!ticking) {
        requestAnimationFrame(() => {
          const y = window.scrollY;
          parallaxElements.forEach((el, i) => {
            const speed = 0.03 + (i * 0.01);
            el.style.transform = `translate3d(0, ${y * speed}px, 0)`;
          });
          ticking = false;
        });
        ticking = true;
      }
    }, { passive: true });
  }

  // ------------------------------------------------------------------
  // 6. Enhance buttons with modern action classes (pill style)
  // ------------------------------------------------------------------
  function enhanceButtons() {
    const ctaTexts = /(empezar|comenzar|contactar|contratar|solicitar|reservar|comprar|cta|action|primary|main)/i;
    document.querySelectorAll('button, a[role="button"], .btn, [class*="button"]').forEach(btn => {
      // Skip header elements to maintain flat navigation structure
      if (btn.closest('header') || btn.closest('nav')) return;

      const text = btn.textContent || '';
      const cls = btn.getAttribute('class') || '';
      if (ctaTexts.test(text) || ctaTexts.test(cls)) {
        btn.classList.add('btn-primary');
      }
    });
  }

  // ------------------------------------------------------------------
  // 7. Navigation Link Setup
  // ------------------------------------------------------------------
  function enhanceNavLinks() {
    document.querySelectorAll('nav a, header a, .nav a, [class*="nav"] a').forEach(a => {
      a.classList.add('nav-link');
    });
  }

  // ------------------------------------------------------------------
  // 8. Dynamic 3D Tilt Effect on Content Cards (Excludes Header/Buttons)
  // ------------------------------------------------------------------
  function initCardTilt() {
    if (window.matchMedia('(pointer: coarse)').matches) return;

    // Target only content cards, exclude header, nav, buttons and link CTAs
    const cardSelectors = '[class*="card"]:not(header *):not(nav *):not(button):not(a[role="button"]):not(.nav-link), [class*="glass"]:not(header *):not(nav *)';
    
    document.querySelectorAll(cardSelectors).forEach(card => {
      if (card.dataset.tiltActive) return;
      card.dataset.tiltActive = 'true';

      card.addEventListener('mousemove', (e) => {
        const rect = card.getBoundingClientRect();
        const x = e.clientX - rect.left;
        const y = e.clientY - rect.top;
        const centerX = rect.width / 2;
        const centerY = rect.height / 2;
        
        // Tilt degrees mapping
        const rotateX = (centerY - y) / 15;
        const rotateY = (x - centerX) / 15;

        card.style.transform = `perspective(1000px) rotateX(${rotateX}deg) rotateY(${rotateY}deg) translateY(-6px) scale(1.015)`;
        card.style.transition = 'transform 0.08s ease-out';
      });

      card.addEventListener('mouseleave', () => {
        card.style.transform = 'perspective(1000px) rotateX(0deg) rotateY(0deg) translateY(0) scale(1)';
        card.style.transition = 'transform 0.4s ease-out';
      });
    });
  }

  // ------------------------------------------------------------------
  // 9. Preloader fade-out
  // ------------------------------------------------------------------
  function initPreloader() {
    const preloader = document.getElementById('preloader');
    if (!preloader) return;

    window.addEventListener('load', () => {
      setTimeout(() => {
        preloader.classList.add('hidden');
      }, 500);
    });

    if (document.readyState === 'complete') {
      setTimeout(() => {
        preloader.classList.add('hidden');
      }, 500);
    }
  }

  // ------------------------------------------------------------------
  // 10. Space themed Aurora elements
  // ------------------------------------------------------------------
  function initAurora() {
    if (document.querySelector('.aurora-bg')) return;

    const aurora = document.createElement('div');
    aurora.className = 'aurora-bg';
    document.body.insertBefore(aurora, document.body.firstChild);
  }

  // ------------------------------------------------------------------
  // 11. Mouse Trail (Logo Blue Space-themed follower)
  // ------------------------------------------------------------------
  function initMouseTrail() {
    if (window.matchMedia('(pointer: coarse)').matches) return;
    if (document.querySelector('.mouse-trail')) return;

    const trail = document.createElement('div');
    trail.className = 'mouse-trail';
    document.body.appendChild(trail);

    let mouseX = 0, mouseY = 0;
    let trailX = 0, trailY = 0;

    document.addEventListener('mousemove', (e) => {
      mouseX = e.clientX;
      mouseY = e.clientY;
    });

    function animateTrail() {
      trailX += (mouseX - trailX) * 0.12;
      trailY += (mouseY - trailY) * 0.12;
      trail.style.transform = `translate3d(${trailX - 14}px, ${trailY - 14}px, 0)`;
      requestAnimationFrame(animateTrail);
    }

    animateTrail();
  }

  // ------------------------------------------------------------------
  // 11.5. Play Hero Video helper
  // ------------------------------------------------------------------
  function playHeroVideo() {
    const video = document.querySelector('video');
    if (video) {
      if (video.paused) {
        video.muted = true;
        video.playsInline = true;
        video.setAttribute('playsinline', '');
        video.setAttribute('muted', '');
        video.setAttribute('autoplay', '');
        video.play().catch(err => {
          console.log("Autoplay was prevented or not supported:", err);
        });
      }
    }
  }

  // ------------------------------------------------------------------
  // 11.8. Update Social Media Links in Footer
  // ------------------------------------------------------------------
  function updateSocialLinks() {
    const fbLink = "https://www.facebook.com/people/Innovai/61585244730831/?mibextid=wwXIfr&rdid=YUjN4UC5bdp7vjaJ&share_url=https%3A%2F%2Fwww.facebook.com%2Fshare%2F17b9V6WRs7%2F%3Fmibextid%3DwwXIfr";
    const igLink = "https://www.instagram.com/innovaicr";
    const liLink = "https://www.linkedin.com/in/innovai-cr-6657703a7?utm_source=share_via&utm_content=profile&utm_medium=member_ios";

    document.querySelectorAll('a').forEach(a => {
      const svg = a.querySelector('svg');
      if (svg) {
        if (svg.classList.contains('lucide-facebook')) {
          a.setAttribute('href', fbLink);
          a.setAttribute('target', '_blank');
          a.setAttribute('rel', 'noopener noreferrer');
        } else if (svg.classList.contains('lucide-instagram')) {
          a.setAttribute('href', igLink);
          a.setAttribute('target', '_blank');
          a.setAttribute('rel', 'noopener noreferrer');
        } else if (svg.classList.contains('lucide-linkedin')) {
          a.setAttribute('href', liLink);
          a.setAttribute('target', '_blank');
          a.setAttribute('rel', 'noopener noreferrer');
        }
      }
    });
  }

  // ------------------------------------------------------------------
  // 11.85. Update Gestor de Nómina Links
  // ------------------------------------------------------------------
  function updateGnomLinks() {
    const targetLink = "https://app-gnom.innovaicr.com/login";
    document.querySelectorAll('a').forEach(a => {
      const href = a.getAttribute('href') || '';
      const text = a.textContent || '';
      if (
        href.includes('gnom.innovaicr.com') || 
        text.toUpperCase().includes('NÓMINA') || 
        text.toUpperCase().includes('NOMINA')
      ) {
        a.setAttribute('href', targetLink);
      }
    });
  }

  // ------------------------------------------------------------------
  // 11.9. Web Chat Widget Integration (Antigravity Light Theme)
  // ------------------------------------------------------------------
  function initWebChat() {
    // Prevent multiple injections
    if (document.querySelector('.webchat-trigger')) return;

    // Create trigger bubble with the InnovAI brand logo icon instead of generic SVG
    const trigger = document.createElement('div');
    trigger.className = 'webchat-trigger';
    trigger.setAttribute('role', 'button');
    trigger.setAttribute('aria-label', 'Abrir chat con agente IA');
    trigger.innerHTML = `
      <img src="/logoInnovaizoom.png" alt="InnovAI Chat" />
    `;

    // Create chat window with agent avatar next to status indicator
    const windowEl = document.createElement('div');
    windowEl.className = 'webchat-window';
    windowEl.innerHTML = `
      <div class="webchat-header">
        <div class="webchat-header-info">
          <div class="webchat-avatar-container">
            <svg class="webchat-avatar-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"></path>
              <circle cx="12" cy="7" r="4"></circle>
            </svg>
            <div class="webchat-header-dot"></div>
          </div>
          <div>
            <div class="webchat-header-title">InnovAI Assistant</div>
            <div class="webchat-header-subtitle">En línea • Agente IA</div>
          </div>
        </div>
        <button class="webchat-close-btn" aria-label="Cerrar chat">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <line x1="18" y1="6" x2="6" y2="18"></line>
            <line x1="6" y1="6" x2="18" y2="18"></line>
          </svg>
        </button>
      </div>
      <div class="webchat-messages"></div>
      <div class="webchat-input-container">
        <input type="text" class="webchat-input" placeholder="Escribe tu mensaje..." aria-label="Mensaje para el asistente">
        <button class="webchat-send-btn" aria-label="Enviar mensaje">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <line x1="22" y1="2" x2="11" y2="13"></line>
            <polygon points="22 2 15 22 11 13 2 9 22 2"></polygon>
          </svg>
        </button>
      </div>
    `;

    document.body.appendChild(trigger);
    document.body.appendChild(windowEl);

    const msgs = windowEl.querySelector('.webchat-messages');
    const input = windowEl.querySelector('.webchat-input');
    const sendBtn = windowEl.querySelector('.webchat-send-btn');
    const closeBtn = windowEl.querySelector('.webchat-close-btn');

    const chatHistory = [];

    // Helper: Scroll to bottom
    function scrollToBottom() {
      msgs.scrollTop = msgs.scrollHeight;
    }

    // Helper: Append message with avatar for agent
    function appendMessageToUI(text, isAgent, isTyping = false) {
      const wrapper = document.createElement('div');
      wrapper.className = `webchat-message-wrapper ${isAgent ? 'agent' : 'user'}`;
      
      if (isAgent) {
        const avatar = document.createElement('div');
        avatar.className = 'webchat-message-avatar';
        avatar.innerHTML = `
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"></path>
            <circle cx="12" cy="7" r="4"></circle>
          </svg>
        `;
        wrapper.appendChild(avatar);
      }
      
      const msgBubble = document.createElement('div');
      msgBubble.className = `webchat-message ${isAgent ? 'agent' : 'user'}${isTyping ? ' typing-msg' : ''}`;
      
      if (isTyping) {
        msgBubble.innerHTML = `
          <div class="typing-indicator">
            <div class="typing-dot"></div>
            <div class="typing-dot"></div>
            <div class="typing-dot"></div>
          </div>
        `;
      } else {
        msgBubble.textContent = text;
      }
      
      wrapper.appendChild(msgBubble);
      msgs.appendChild(wrapper);
      scrollToBottom();
      return wrapper;
    }

    // Add initial agent greeting message
    const welcomeText = '¡Hola! Soy tu asistente virtual de InnovAI. Estoy aquí para guiarte sobre nuestras soluciones de IA, facturación POS o asesoría contable. ¿En qué puedo ayudarte hoy?';
    appendMessageToUI(welcomeText, true);
    
    // Add to history
    chatHistory.push({ role: 'model', content: welcomeText });

    let isWaitingForAgent = false;

    async function handleSend() {
      const text = input.value.trim();
      if (!text || isWaitingForAgent) return;

      input.value = '';
      isWaitingForAgent = true;

      // Add user message to UI
      appendMessageToUI(text, false);

      // Add typing indicator
      const typingWrapper = appendMessageToUI('', true, true);

      // Prepare payload history (take last 10 messages)
      const payloadHistory = chatHistory.slice(-10).map(h => ({
        role: h.role,
        content: h.content
      }));

      // Push current user message to local history
      chatHistory.push({ role: 'user', content: text });

      try {
        const response = await fetch('/api/agent-chat', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json'
          },
          body: JSON.stringify({
            message: text,
            history: payloadHistory
          })
        });

        // Remove typing indicator
        if (typingWrapper.parentNode) {
          typingWrapper.remove();
        }

        if (!response.ok) {
          throw new Error(`Server status: ${response.status}`);
        }

        const data = await response.json();
        
        // Add agent response to UI
        appendMessageToUI(data.message || 'Disculpa, no obtuve una respuesta válida.', true);

        // Push agent response to local history
        chatHistory.push({ role: 'model', content: data.message || '' });

      } catch (error) {
        console.error('Error fetching chat response:', error);
        if (typingWrapper.parentNode) {
          typingWrapper.remove();
        }

        appendMessageToUI('Hubo un error de conexión con el asistente virtual. Por favor, inténtalo de nuevo.', true);
      } finally {
        isWaitingForAgent = false;
      }
    }

    // Toggle window open/close
    trigger.addEventListener('click', () => {
      windowEl.classList.toggle('open');
      if (windowEl.classList.contains('open')) {
        input.focus();
        scrollToBottom();
      }
    });

    closeBtn.addEventListener('click', () => {
      windowEl.classList.remove('open');
    });

    sendBtn.addEventListener('click', handleSend);

    input.addEventListener('keydown', (e) => {
      if (e.key === 'Enter') {
        handleSend();
      }
    });
  }

  // ------------------------------------------------------------------
  // 12. Inject Referral Button in Main Nav
  // ------------------------------------------------------------------
  function injectReferralButton() {
    if (document.querySelector('.innovai-referral-btn')) return;

    // Find the nav inside the header
    const nav = document.querySelector('header nav, [class*="header"] nav');
    if (!nav) return;

    const btn = document.createElement('a');
    btn.href = '/referidos.html';
    btn.className = 'innovai-referral-btn';
    btn.setAttribute('aria-label', 'Ir al Programa de Referidos');
    btn.innerHTML = '🤝 Referir';
    nav.appendChild(btn);
  }

  // ------------------------------------------------------------------
  // 13. Run All Hooks
  // ------------------------------------------------------------------
  function run() {
    hideStatsSection();
    relocateCostaRicaBadge();
    autoReveal();
    enhanceButtons();
    enhanceNavLinks();
    initReveal();
    initParallax();
    initPreloader();
    initAurora();
    initMouseTrail();
    initCardTilt();
    playHeroVideo();
    updateSocialLinks();
    updateGnomLinks();
    initWebChat();
    injectReferralButton();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', run);
  } else {
    run();
  }

  // ------------------------------------------------------------------
  // 13. Observe React DOM changes & re-run hooks
  // ------------------------------------------------------------------
  let debounce;
  const domObserver = new MutationObserver(() => {
    clearTimeout(debounce);
    debounce = setTimeout(() => {
      hideStatsSection();
      relocateCostaRicaBadge();
      autoReveal();
      enhanceButtons();
      enhanceNavLinks();
      initReveal();
      initCardTilt();
      playHeroVideo();
      updateSocialLinks();
      updateGnomLinks();
      initWebChat();
      injectReferralButton();
    }, 250);
  });

  domObserver.observe(document.body, { childList: true, subtree: true });
})();

