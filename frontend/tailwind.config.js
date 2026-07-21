/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{vue,js,ts,jsx,tsx}'],
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        'on-secondary': '#303030',
        'primary-fixed': '#ffdad4',
        secondary: '#c8c6c5',
        error: '#ffb4ab',
        'on-surface-variant': '#ebbbb4',
        'on-primary-container': '#5c0000',
        'surface-container-highest': '#353534',
        'primary-fixed-dim': '#ffb4a8',
        'tertiary-fixed': '#e4e2e1',
        'on-primary': '#690100',
        'on-tertiary': '#303030',
        'on-tertiary-fixed': '#1b1c1c',
        outline: '#b18780',
        'surface-container-lowest': '#0e0e0e',
        'outline-variant': '#603e39',
        'secondary-fixed': '#e4e2e1',
        'error-container': '#93000a',
        'surface-container-high': '#2a2a2a',
        'primary-container': '#ff5540',
        'surface-bright': '#3a3939',
        'surface-tint': '#ffb4a8',
        'on-secondary-fixed-variant': '#474746',
        'on-background': '#e5e2e1',
        'surface-container': '#201f1f',
        'inverse-on-surface': '#313030',
        'surface-container-low': '#1c1b1b',
        background: '#131313',
        'on-secondary-container': '#b7b5b4',
        surface: '#131313',
        primary: '#ffb4a8',
        'on-primary-fixed': '#410000',
        'secondary-fixed-dim': '#c8c6c5',
        'on-tertiary-container': '#292a2a',
        'tertiary-container': '#919090',
        'secondary-container': '#474746',
        'on-error-container': '#ffdad6',
        'on-surface': '#e5e2e1',
        'on-error': '#690005',
        'tertiary-fixed-dim': '#c8c6c6',
        'on-primary-fixed-variant': '#930100',
        'on-tertiary-fixed-variant': '#474747',
        'inverse-primary': '#c00100',
        'on-secondary-fixed': '#1b1c1c',
        tertiary: '#c8c6c6',
        'inverse-surface': '#e5e2e1',
        'surface-dim': '#131313',
        'surface-variant': '#353534'
      },
      borderRadius: {
        DEFAULT: '0.25rem',
        lg: '0.5rem',
        xl: '0.75rem',
        full: '9999px'
      },
      spacing: {
        'margin-desktop': '40px',
        'gutter-desktop': '24px',
        'margin-mobile': '16px',
        'gutter-mobile': '16px',
        'container-max': '1440px',
        'base-unit': '4px'
      },
      fontFamily: {
        'headline-md': ['Plus Jakarta Sans'],
        'body-sm': ['Inter'],
        'headline-lg-mobile': ['Plus Jakarta Sans'],
        'headline-lg': ['Plus Jakarta Sans'],
        'label-md': ['Geist'],
        'display-lg': ['Plus Jakarta Sans'],
        'label-sm': ['Geist'],
        'body-lg': ['Inter']
      },
      fontSize: {
        'headline-md': ['20px', { lineHeight: '28px', fontWeight: '600' }],
        'body-sm': ['14px', { lineHeight: '20px', fontWeight: '400' }],
        'headline-lg-mobile': ['24px', { lineHeight: '32px', fontWeight: '700' }],
        'headline-lg': ['32px', { lineHeight: '40px', letterSpacing: '-0.01em', fontWeight: '700' }],
        'label-md': ['12px', { lineHeight: '16px', letterSpacing: '0.05em', fontWeight: '500' }],
        'display-lg': ['48px', { lineHeight: '56px', letterSpacing: '-0.02em', fontWeight: '800' }],
        'label-sm': ['10px', { lineHeight: '14px', letterSpacing: '0.03em', fontWeight: '600' }],
        'body-lg': ['16px', { lineHeight: '24px', fontWeight: '400' }]
      }
    }
  },
  plugins: []
}
