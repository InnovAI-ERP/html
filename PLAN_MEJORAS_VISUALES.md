# Plan de Mejoras Visuales y Animaciones Sutiles

## 1. Diagnóstico Visual Actual

La web utiliza un stack React + Tailwind CSS con un tema oscuro "deep navy" (`#0A192F` aproximado) y acento turquesa (`#40E0D0`).

| Elemento | Estado Actual |
|----------|---------------|
| **Fondo** | Gradiente 135° `hsl(navy)` → `hsl(background)` |
| **Glassmorphism** | `.glass-card` con `blur(12px)`, borde `rgba(255,255,255,0.1)`, fondo `rgba(255,255,255,0.03)` |
| **Botones** | `.btn-primary` (turquesa sólido, texto oscuro) y `.btn-secondary` (borde turquesa) |
| **Tipografía** | Tailwind: `text-2xl` a `text-7xl`, pesos 500/600/700/900. Tracking tighter en títulos. |
| **Sombras** | `shadow-lg`/`shadow-2xl` estándar. Glows custom en hover: `0 0 20px rgba(64,224,208,0.4)` |
| **Animaciones** | `hover-card` (translateY -8px), `animate-bounce`, `animate-spin`, `typing-cursor` (blink), transiciones 0.3s |
| **Microinteracciones** | `group-hover:scale-105`, `group-hover:scale-110`, `group-hover:opacity-100`, `active:scale-95` |

---

## 2. Filosofía de Mejora

> **"Pequeños cambios que no quiebran la armonía, pero elevan la percepción de calidad."**

- Todo debe sentirse **"más vivo"** sin competir visualmente con el contenido.
- Mantener el **ratio de contraste** sobre 4.5:1 para accesibilidad.
- Usar **easing curves** personalizados para sensación "premium".
- Las animaciones deben ser **opt-in** (reducidas para `prefers-reduced-motion`).

---

## 3. Mejoras Detalladas

### 3.1 Animaciones de Entrada (Fade-in + Slide-up)

Problema: Los elementos aparecen de forma abrupta al hacer scroll.

**Solución:** Implementar `IntersectionObserver` + clase CSS para animaciones escalonadas (staggered).

```css
/* === AÑADIR AL CSS GLOBAL === */

/* Base de animación de entrada */
.reveal {
  opacity: 0;
  transform: translateY(24px);
  transition: opacity 0.7s cubic-bezier(0.22, 1, 0.36, 1),
              transform 0.7s cubic-bezier(0.22, 1, 0.36, 1);
}

.reveal.visible {
  opacity: 1;
  transform: translateY(0);
}

/* Escalonado para listas/cards (hasta 8 elementos) */
.reveal-delay-1 { transition-delay: 0.08s; }
.reveal-delay-2 { transition-delay: 0.16s; }
.reveal-delay-3 { transition-delay: 0.24s; }
.reveal-delay-4 { transition-delay: 0.32s; }
.reveal-delay-5 { transition-delay: 0.40s; }
.reveal-delay-6 { transition-delay: 0.48s; }

/* Respetar prefers-reduced-motion */
@media (prefers-reduced-motion: reduce) {
  .reveal {
    opacity: 1;
    transform: none;
    transition: none;
  }
}
```

```js
// === AÑADIR COMO SNIPPET JS EN index.html O EN EL BUNDLE ===
const revealObserver = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.classList.add('visible');
      revealObserver.unobserve(entry.target); // animar una sola vez
    }
  });
}, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });

document.querySelectorAll('.reveal').forEach(el => revealObserver.observe(el));
```

**Implementación:** Agregar la clase `reveal` (y `reveal-delay-N` para cards) a los elementos principales: Hero, secciones, cards de servicios, testimonios.

---

### 3.2 Microinteracciones de Hover (Botones, Tarjetas, Enlaces)

#### 3.2.1 Botones — Glow pulsante sutil

Actualmente los botones tienen un glow estático en hover. Mejorarlo con un **efecto de pulso sutil** en reposo para el botón principal de CTA (indica disponibilidad).

```css
/* Sustituir / ampliar .btn-primary */
.btn-primary {
  /* ...estilos actuales... */
  position: relative;
  overflow: hidden;
  transition: all 0.35s cubic-bezier(0.22, 1, 0.36, 1);
}

/* Glow en hover más difuso y premium */
.btn-primary:hover {
  box-shadow: 0 0 30px rgba(64, 224, 208, 0.35), 0 0 60px rgba(64, 224, 208, 0.15);
  transform: translateY(-2px) scale(1.02);
}

.btn-primary:active {
  transform: translateY(0) scale(0.97);
}

/* Efecto de ripple sutil en click (opcional, via JS) */
.btn-primary::after {
  content: '';
  position: absolute;
  top: 50%; left: 50%;
  width: 0; height: 0;
  background: rgba(255,255,255,0.25);
  border-radius: 50%;
  transform: translate(-50%, -50%);
  transition: width 0.5s ease, height 0.5s ease, opacity 0.5s ease;
  opacity: 0;
  pointer-events: none;
}

.btn-primary:active::after {
  width: 250px; height: 250px;
  opacity: 1;
  transition: 0s;
}
```

#### 3.2.2 Tarjetas glass — Efecto de "reflejo" en hover

```css
/* Ampliar .hover-card */
.hover-card {
  transition: all 0.5s cubic-bezier(0.22, 1, 0.36, 1);
  position: relative;
  overflow: hidden;
}

.hover-card:hover {
  transform: translateY(-10px) scale(1.01);
  box-shadow: 0 20px 40px rgba(0,0,0,0.45), 0 0 0 1px rgba(64,224,208,0.15);
  border-color: rgba(64, 224, 208, 0.35);
}

/* Brillo sutil en esquina superior al hacer hover */
.hover-card::before {
  content: '';
  position: absolute;
  top: -50%; left: -50%;
  width: 200%; height: 200%;
  background: radial-gradient(circle at 30% 30%, rgba(255,255,255,0.06) 0%, transparent 60%);
  opacity: 0;
  transition: opacity 0.5s ease;
  pointer-events: none;
  z-index: 0;
}

.hover-card:hover::before {
  opacity: 1;
}
```

#### 3.2.3 Enlaces de navegación — Underline animado

```css
.nav-link {
  position: relative;
  color: hsl(var(--muted-foreground));
  transition: color 0.3s ease;
}

.nav-link::after {
  content: '';
  position: absolute;
  bottom: -4px;
  left: 50%;
  width: 0;
  height: 2px;
  background: hsl(var(--turquoise));
  transition: width 0.35s cubic-bezier(0.22, 1, 0.36, 1), left 0.35s cubic-bezier(0.22, 1, 0.36, 1);
  border-radius: 2px;
}

.nav-link:hover {
  color: hsl(var(--foreground));
}

.nav-link:hover::after {
  width: 100%;
  left: 0;
}
```

---

### 3.3 Smooth Scrolling y Parallax Sutil

```css
html {
  scroll-behavior: smooth;
}

/* Parallax sutil para los blobs de fondo (blur-3xl / blur-[120px]) */
.parallax-bg {
  will-change: transform;
  transition: transform 0.1s linear; /* actualizado via JS */
}
```

```js
// Parallax sutil para elementos de fondo
const parallaxElements = document.querySelectorAll('.parallax-bg');
window.addEventListener('scroll', () => {
  const y = window.scrollY;
  parallaxElements.forEach((el, i) => {
    const speed = 0.05 + (i * 0.02);
    el.style.transform = `translateY(${y * speed}px)`;
  });
}, { passive: true });
```

**Nota:** Si ya existe `scroll-behavior:smooth` en el body (detectado en el CSS actual), mantenerlo. El parallax debe aplicarse **solo** a los elementos decorativos de fondo (los blobs de color turquesa/azul que ya tienen `blur-[120px]`).

---

### 3.4 Ajustes de Paleta de Colores (Mayor Contraste y Profundidad)

#### 3.4.1 Ajustes HSL para mejor legibilidad

El turquesa actual (`174 72% 56%`) es brillante. El fondo es muy oscuro. Las mejoras son ajustes de **matiz** y **saturación**, no cambios drásticos.

```css
:root {
  /* Ajustes sutiles: ligeramente más brillante para mejor contraste */
  --turquoise: 174 72% 58%;        /* antes: 56% lightness */
  --turquoise-hover: 174 72% 48%;  /* antes: 46% */
  --primary: 174 72% 58%;
  --accent: 174 72% 58%;
  --ring: 174 72% 58%;

  /* Fondo secundario con un toque más de luminosidad para cards */
  --secondary: 217 32% 19%;        /* antes: 17% */
  --muted: 217 32% 19%;
  --border: 217 32% 22%;           /* antes: 17% — bordes ligeramente más visibles */
  --input: 217 32% 22%;

  /* Texto secundario: un poco más claro para legibilidad */
  --muted-foreground: 215 20% 72%;   /* antes: 65% */

  /* Nuevo: color de super-acento para estados activos */
  --turquoise-glow: 174 72% 56%;
}
```

#### 3.4.2 Gradiente de texto más suave

```css
/* Reemplazar .text-gradient */
.text-gradient {
  background: linear-gradient(135deg, #ffffff 0%, hsl(var(--turquoise)) 70%, #a5f3f0 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-size: 200% 200%;
  animation: gradient-shift 8s ease infinite;
}

@keyframes gradient-shift {
  0% { background-position: 0% 50%; }
  50% { background-position: 100% 50%; }
  100% { background-position: 0% 50%; }
}

@media (prefers-reduced-motion: reduce) {
  .text-gradient { animation: none; }
}
```

---

### 3.5 Sombras y Profundidad (Layered Shadows)

Las sombras actuales son `shadow-lg` (Tailwind) y `0 8px 32px #0000005e`. Se modernizarán con **layered shadows** para simular luz ambiental + direccional.

```css
/* Nueva clase para cards premium */
.glass-card-shadow {
  background: rgba(255, 255, 255, 0.03);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border: 1px solid rgba(255, 255, 255, 0.1);
  box-shadow:
    0 1px 1px rgba(0,0,0,0.12),
    0 2px 2px rgba(0,0,0,0.12),
    0 4px 4px rgba(0,0,0,0.12),
    0 8px 16px rgba(0,0,0,0.25),
    0 16px 32px rgba(0,0,0,0.35);
  transition: box-shadow 0.5s cubic-bezier(0.22, 1, 0.36, 1),
              transform 0.5s cubic-bezier(0.22, 1, 0.36, 1),
              border-color 0.3s ease;
}

.glass-card-shadow:hover {
  box-shadow:
    0 1px 1px rgba(0,0,0,0.15),
    0 4px 4px rgba(0,0,0,0.15),
    0 8px 8px rgba(0,0,0,0.15),
    0 16px 32px rgba(0,0,0,0.30),
    0 32px 64px rgba(0,0,0,0.40),
    0 0 0 1px rgba(64, 224, 208, 0.2);
  transform: translateY(-8px);
  border-color: rgba(64, 224, 208, 0.3);
}
```

---

### 3.6 Espaciados y Ritmo Vertical

Actualmente el spacing es consistente (Tailwind), pero el ritmo en secciones largas puede sentirse monótono.

```css
/* Variación de padding entre secciones para crear "respiración" */
.section-breathe {
  padding-top: 6rem;
  padding-bottom: 6rem;
}

.section-breathe-lg {
  padding-top: 8rem;
  padding-bottom: 8rem;
}

/* Separadores sutil entre secciones */
.section-divider {
  border-top: 1px solid rgba(255, 255, 255, 0.04);
  background: linear-gradient(90deg, transparent 0%, rgba(64,224,208,0.05) 50%, transparent 100%);
  height: 1px;
  width: 100%;
  margin: 0 auto;
  max-width: 60%;
}
```

**Instrucción:** Intercalar `.section-divider` entre secciones de la landing page para crear un ritmo visual sutil.

---

### 3.7 Tipografía (Legibilidad y Jerarquía)

#### 3.7.1 Ajustes de line-height y tracking

```css
/* Mejorar legibilidad en párrafos largos */
.prose-custom p {
  line-height: 1.75;
  letter-spacing: 0.01em;
}

/* Títulos: más espaciado para evitar sensación de "apretado" */
h1, h2, h3 {
  text-wrap: balance;
}

h1 {
  line-height: 1.1;
  letter-spacing: -0.02em;
}

h2 {
  line-height: 1.2;
  letter-spacing: -0.01em;
}

/* Subtítulos: peso medium + color muted más claro */
.subtitle {
  font-weight: 500;
  color: hsl(var(--muted-foreground));
  line-height: 1.6;
  max-width: 65ch; /* limitar ancho para legibilidad */
}
```

#### 3.7.2 Efecto de "gradiente de subrayado" en títulos importantes

```css
.heading-accent {
  position: relative;
  display: inline-block;
}

.heading-accent::after {
  content: '';
  position: absolute;
  bottom: 4px;
  left: 0;
  width: 100%;
  height: 8px;
  background: linear-gradient(90deg, rgba(64,224,208,0.35) 0%, transparent 100%);
  border-radius: 4px;
  z-index: -1;
  transform: skewX(-8deg);
  transition: height 0.3s ease, background 0.3s ease;
}

.heading-accent:hover::after {
  height: 12px;
  background: linear-gradient(90deg, rgba(64,224,208,0.45) 0%, transparent 90%);
}
```

---

### 3.8 Glassmorphism Avanzado (Bordes luminosos)

```css
/* Glass card con borde luminoso que "respira" */
.glass-card-animated {
  background: rgba(255, 255, 255, 0.03);
  backdrop-filter: blur(14px);
  -webkit-backdrop-filter: blur(14px);
  border: 1px solid rgba(255, 255, 255, 0.08);
  box-shadow: 0 8px 32px rgba(0,0,0,0.35);
  position: relative;
  overflow: hidden;
}

/* Borde animado con pseudo-elemento */
.glass-card-animated::before {
  content: '';
  position: absolute;
  inset: -1px;
  border-radius: inherit;
  padding: 1px;
  background: linear-gradient(135deg, rgba(64,224,208,0.4) 0%, rgba(255,255,255,0.1) 40%, rgba(255,255,255,0.1) 60%, rgba(64,224,208,0.2) 100%);
  -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
  -webkit-mask-composite: xor;
  mask-composite: exclude;
  opacity: 0.6;
  transition: opacity 0.5s ease;
  pointer-events: none;
}

.glass-card-animated:hover::before {
  opacity: 1;
}
```

---

### 3.9 Indicadores de Estado y Loading

#### 3.9.1 Skeleton loading para contenido dinámico

```css
.skeleton {
  background: linear-gradient(
    90deg,
    rgba(255,255,255,0.03) 25%,
    rgba(255,255,255,0.07) 50%,
    rgba(255,255,255,0.03) 75%
  );
  background-size: 200% 100%;
  animation: skeleton-shimmer 1.5s infinite;
  border-radius: var(--radius);
}

@keyframes skeleton-shimmer {
  0% { background-position: 200% 0; }
  100% { background-position: -200% 0; }
}
```

#### 3.9.2 Spinner de carga con acento turquesa

```css
.loader-turquoise {
  width: 24px;
  height: 24px;
  border: 2px solid rgba(255,255,255,0.1);
  border-top-color: hsl(var(--turquoise));
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
}
```

---

### 3.10 Scrollbar Personalizada

```css
/* WebKit scrollbar */
::-webkit-scrollbar {
  width: 8px;
  height: 8px;
}

::-webkit-scrollbar-track {
  background: hsl(var(--background));
}

::-webkit-scrollbar-thumb {
  background: hsl(var(--secondary));
  border-radius: 4px;
  border: 2px solid hsl(var(--background));
}

::-webkit-scrollbar-thumb:hover {
  background: hsl(var(--muted-foreground));
}

::-webkit-scrollbar-corner {
  background: hsl(var(--background));
}

/* Firefox */
* {
  scrollbar-width: thin;
  scrollbar-color: hsl(var(--secondary)) hsl(var(--background));
}
```

---

### 3.11 Cursor y Focus States

```css
/* Focus ring más visible y con acento */
:focus-visible {
  outline: 2px solid hsl(var(--turquoise));
  outline-offset: 3px;
  border-radius: 4px;
}

/* Remover outline por defecto, mantener el visible */
:focus:not(:focus-visible) {
  outline: none;
}

/* Cursor custom para elementos interactivos (opcional, si la marca lo permite) */
.interactive-cursor {
  cursor: pointer;
}
```

---

### 3.12 Fondo Animado (Gradiente sutil)

El fondo actual es un gradiente estático. Añadir un **movimiento sutil** en los blobs de fondo para que la página se sienta viva.

```css
@keyframes blob-float {
  0%, 100% { transform: translate(0, 0) scale(1); }
  33% { transform: translate(20px, -30px) scale(1.05); }
  66% { transform: translate(-15px, 15px) scale(0.95); }
}

.animated-blob {
  animation: blob-float 20s ease-in-out infinite;
  filter: blur(120px);
  opacity: 0.35;
  will-change: transform;
}

.animated-blob:nth-child(2) {
  animation-delay: -5s;
  animation-duration: 25s;
}

.animated-blob:nth-child(3) {
  animation-delay: -10s;
  animation-duration: 18s;
}

@media (prefers-reduced-motion: reduce) {
  .animated-blob { animation: none; }
}
```

---

### 3.13 Toast/Notificación — Animación mejorada

Ya existe animación `data-[state=open]:animate-in` y `data-[state=closed]:animate-out`. Mejorar el easing:

```css
/* Aplicar a los toast/sonner existentes */
.toast-animated {
  animation: slide-in-top 0.45s cubic-bezier(0.22, 1, 0.36, 1) forwards,
             fade-in 0.35s ease forwards;
}

@keyframes slide-in-top {
  from { transform: translateY(-120%); opacity: 0; }
  to   { transform: translateY(0); opacity: 1; }
}

@keyframes fade-in {
  from { opacity: 0; }
  to   { opacity: 1; }
}
```

---

## 4. Checklist de Implementación

| Paso | Acción | Archivo(s) |
|------|--------|------------|
| 1 | Agregar el bloque CSS de "Animaciones de Entrada" y "Scrollbar" al final del CSS global o en un archivo `enhancements.css` que se importe después del build. | `assets/index-*.css` (o fuente) |
| 2 | Agregar el script `IntersectionObserver` al `index.html` dentro de `<script type="module">` justo antes del cierre de `</body>` o integrarlo en el bundle React. | `index.html` o bundle JS |
| 3 | Agregar clases `reveal` y `reveal-delay-*` a los elementos principales del DOM (hero, secciones, cards). | Código fuente React |
| 4 | Sustituir las clases de cards existentes por `.glass-card-shadow` o `.glass-card-animated` donde se requiera mayor nivel de detalle. | Código fuente React |
| 5 | Ajustar las variables CSS `:root` con los nuevos valores HSL (más legibilidad). | `assets/index-*.css` (o fuente) |
| 6 | Agregar la clase `text-gradient` mejorada a los títulos principales. | Código fuente React |
| 7 | Agregar `parallax-bg` a los blobs de fondo existentes y el script de parallax. | `index.html` + CSS |
| 8 | Verificar que todas las animaciones respetan `@media (prefers-reduced-motion: reduce)`. | CSS global |
| 9 | Probar el contraste de los nuevos colores con una herramienta de accesibilidad. | QA visual |
| 10 | Asegurar que el botón de WhatsApp (verde `#25D366`) no compita visualmente con el botón CTA turquesa. Si es necesario, reducir su glow o usar escala menor en hover. | CSS específico WhatsApp |

---

## 5. Medición de Éxito

- **Lighthouse Performance:** Mantener > 90 (las animaciones deben usar `transform` y `opacity` para evitar layout thrashing).
- **Lighthouse Accessibility:** Contraste de texto > 4.5:1, focus states visibles, `prefers-reduced-motion` respetado.
- **Percepción visual:** La página debe sentirse "más viva" y moderna sin que el usuario sea capaz de identificar un cambio específico drástico.

---

*Plan generado el 2026-06-11. Aplicar cambios de forma incremental para validar cada mejora antes de continuar con la siguiente.*
