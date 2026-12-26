import { useRef, useState } from 'react'
import { Outlet } from 'react-router'
import { Menu, X } from 'lucide-react'

import Sidebar from '../components/Sidebar.jsx'

function AppLayout() {
  const [sidebarOpen, setSidebarOpen] = useState(false)
  const menuButton = useRef(null)

  function closeSidebar() {
    setSidebarOpen(false)
    menuButton.current?.focus()
  }

  function handleKeyDown(event) {
    if (event.key === 'Escape' && sidebarOpen) {
      closeSidebar()
    }
  }

  return (
    <div
      className={`app-container ${sidebarOpen ? 'menu-open' : ''}`}
      onKeyDown={handleKeyDown}
    >
      <header className="mobile-header">
        <span className="mobile-logo">FinSight</span>

        <button
          ref={menuButton}
          type="button"
          className="menu-button"
          aria-label={sidebarOpen ? 'Close menu' : 'Open menu'}
          aria-expanded={sidebarOpen}
          aria-controls="main-sidebar"
          onClick={() => setSidebarOpen(!sidebarOpen)}
        >
          {sidebarOpen ? <X size={24} /> : <Menu size={24} />}
        </button>
      </header>

      <Sidebar onNavigate={closeSidebar} />

      <main className="main-content">
        <div className="page-container">
          <Outlet />
        </div>
      </main>
    </div>
  )
}

export default AppLayout