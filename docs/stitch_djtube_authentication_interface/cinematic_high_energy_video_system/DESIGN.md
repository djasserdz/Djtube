---
name: Cinematic High-Energy Video System
colors:
  surface: '#131313'
  surface-dim: '#131313'
  surface-bright: '#3a3939'
  surface-container-lowest: '#0e0e0e'
  surface-container-low: '#1c1b1b'
  surface-container: '#201f1f'
  surface-container-high: '#2a2a2a'
  surface-container-highest: '#353534'
  on-surface: '#e5e2e1'
  on-surface-variant: '#ebbbb4'
  inverse-surface: '#e5e2e1'
  inverse-on-surface: '#313030'
  outline: '#b18780'
  outline-variant: '#603e39'
  surface-tint: '#ffb4a8'
  primary: '#ffb4a8'
  on-primary: '#690100'
  primary-container: '#ff5540'
  on-primary-container: '#5c0000'
  inverse-primary: '#c00100'
  secondary: '#c8c6c5'
  on-secondary: '#303030'
  secondary-container: '#474746'
  on-secondary-container: '#b7b5b4'
  tertiary: '#c8c6c6'
  on-tertiary: '#303030'
  tertiary-container: '#919090'
  on-tertiary-container: '#292a2a'
  error: '#ffb4ab'
  on-error: '#690005'
  error-container: '#93000a'
  on-error-container: '#ffdad6'
  primary-fixed: '#ffdad4'
  primary-fixed-dim: '#ffb4a8'
  on-primary-fixed: '#410000'
  on-primary-fixed-variant: '#930100'
  secondary-fixed: '#e4e2e1'
  secondary-fixed-dim: '#c8c6c5'
  on-secondary-fixed: '#1b1c1c'
  on-secondary-fixed-variant: '#474746'
  tertiary-fixed: '#e4e2e1'
  tertiary-fixed-dim: '#c8c6c6'
  on-tertiary-fixed: '#1b1c1c'
  on-tertiary-fixed-variant: '#474747'
  background: '#131313'
  on-background: '#e5e2e1'
  surface-variant: '#353534'
typography:
  display-lg:
    fontFamily: Plus Jakarta Sans
    fontSize: 48px
    fontWeight: '800'
    lineHeight: 56px
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Plus Jakarta Sans
    fontSize: 32px
    fontWeight: '700'
    lineHeight: 40px
    letterSpacing: -0.01em
  headline-lg-mobile:
    fontFamily: Plus Jakarta Sans
    fontSize: 24px
    fontWeight: '700'
    lineHeight: 32px
  headline-md:
    fontFamily: Plus Jakarta Sans
    fontSize: 20px
    fontWeight: '600'
    lineHeight: 28px
  body-lg:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  body-sm:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  label-md:
    fontFamily: Geist
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
    letterSpacing: 0.05em
  label-sm:
    fontFamily: Geist
    fontSize: 10px
    fontWeight: '600'
    lineHeight: 14px
    letterSpacing: 0.03em
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  base-unit: 4px
  gutter-desktop: 24px
  gutter-mobile: 16px
  margin-desktop: 40px
  margin-mobile: 16px
  container-max: 1440px
---

## Brand & Style

This design system is engineered for a high-performance video ecosystem. The brand personality is professional and authoritative yet hums with the kinetic energy of modern digital media. It targets a creator-centric audience that demands speed, clarity, and a "cinema-first" viewing experience.

The visual style is a fusion of **Corporate Modern** and **High-Contrast Bold**. It prioritizes content immersion by using deep, obsidian surfaces that recede, allowing vibrant primary accents and high-fidelity video thumbnails to command attention. The interface feels precision-machined, utilizing rigorous alignment and purposeful whitespace to maintain order in information-dense environments.

## Colors

The palette is anchored by a "YouTube Red" primary (#FF0000), reserved strictly for critical actions, active states, and brand signatures. This creates a high-energy focal point against the dark architecture.

The background hierarchy utilizes three tiers of charcoal:
- **Base (Neutral):** #0F0F0F for the main canvas to maximize contrast with video content.
- **Surface (Secondary):** #282828 for persistent navigation elements and sidebars.
- **Elevation (Tertiary):** #3F3F3F for hover states and interactive containers.

Text is rendered in pure white (#FFFFFF) for primary content and a muted grey (#AAAAAA) for secondary metadata to ensure a clear information hierarchy.

## Typography

The typographic system uses a multi-font approach to balance personality with technical precision. 
- **Plus Jakarta Sans** is used for headlines and display text, providing a modern, friendly, yet bold character that feels premium.
- **Inter** handles all body copy, chosen for its exceptional legibility at small sizes and neutral tone.
- **Geist** is utilized for labels, timestamps, and technical metadata (like view counts or durations), offering a mono-inspired, developer-grade precision that fits the high-tech video context.

For mobile, headlines scale down to prevent awkward line breaks, while body sizes remain constant to preserve accessibility.

## Layout & Spacing

The layout follows a **Fluid Grid** model with a maximum container width of 1440px. On desktop, the system utilizes a 12-column grid. Video feeds reflow based on container width: 4 columns on large desktop, 3 on small desktop, 2 on tablet, and 1 on mobile.

Spacing is based on a 4px scale to ensure mathematical alignment across all UI components.
- **Desktop:** 24px gutters provide breathing room between video thumbnails.
- **Mobile:** Gutters and side margins compress to 16px to maximize the horizontal real estate for video players.
- **Content Blocks:** Vertical rhythm is maintained by 40px gaps between sections (e.g., between "Recommended" and "Trending").

## Elevation & Depth

In this dark-mode system, depth is conveyed through **Tonal Layers** rather than heavy shadows. Since pure black backgrounds absorb shadow, we use subtle luminance shifts to indicate elevation:

1.  **Level 0 (Base):** #0F0F0F – Main background.
2.  **Level 1 (Cards/Sidebars):** #1E1E1E – Slight lift from the base.
3.  **Level 2 (Modals/Popovers):** #282828 with a 1px solid border of #3F3F3F.

To enhance the high-energy feel, a **Primary-Tinted Glow** is used sparingly for active states. For example, a focused thumbnail or an active "Live" badge may feature a soft #FF0000 outer glow with a 12px blur at 20% opacity.

## Shapes

The shape language is consistently "Rounded" to soften the high-contrast professional aesthetic, making the platform feel approachable. 
- Standard components (buttons, input fields) use a **0.5rem (8px)** radius.
- Larger containers like video thumbnails and cards use **1rem (16px)** to create a distinct, modern look that separates content from the UI chrome.
- Interactive indicators (like notification pips) are fully rounded (pill-shaped).

## Components

### Buttons
- **Primary:** Solid #FF0000 background with white text. High-contrast, bold weight.
- **Secondary:** Semi-transparent white (10% opacity) with white text.
- **Ghost:** No background, #FF0000 or white text, used for low-priority actions.

### Video Thumbnails
The core component. Features 16px rounded corners. Metadata (duration) is overlaid in a bottom-right Geist-font badge with a black semi-transparent background (80% opacity).

### Input Fields
Dark #1E1E1E background with a 1px #3F3F3F border. On focus, the border shifts to #FF0000. 8px roundedness.

### Chips (Categories)
Used for video tagging and filtering. Pill-shaped. Inactive state: #282828 background. Active state: White background with #0F0F0F text.

### Lists & Navigation
Sidebar items use a 12px horizontal padding. The active state is indicated by a 3px vertical "YouTube Red" bar on the far left and a subtle #282828 background tint.

### Progress Bars
The video seek bar uses #FF0000 for the progress and #3F3F3F for the rail, with a height of 4px that expands to 6px on hover for better touch/click targets.