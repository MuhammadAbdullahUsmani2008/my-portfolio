import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import '@fontsource-variable/bricolage-grotesque'
import '@fontsource-variable/inter'
import '@fontsource/jetbrains-mono/latin-400.css'
import '@fontsource/jetbrains-mono/latin-500.css'
import './index.css'
import App from './App.jsx'

// Start looping decorative animations only once the page is loaded and the browser is idle
const markIdle = () => document.documentElement.classList.add('is-idle')
const whenIdle = () =>
  'requestIdleCallback' in window ? requestIdleCallback(markIdle, { timeout: 4000 }) : setTimeout(markIdle, 2500)
if (document.readyState === 'complete') whenIdle()
else window.addEventListener('load', whenIdle, { once: true })

createRoot(document.getElementById('root')).render(
  <StrictMode>
    <App />
  </StrictMode>,
)
