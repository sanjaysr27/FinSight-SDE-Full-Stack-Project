import { NavLink } from 'react-router'
import {
  ChartNoAxesCombined,
  LayoutDashboard,
  Wallet,
  ChartPie,
} from 'lucide-react'

const navigationItems = [
  {
    name: 'Dashboard',
    path: '/',
    icon: LayoutDashboard,
  },
  {
    name: 'Portfolios',
    path: '/portfolios',
    icon: Wallet,
  },
  {
    name: 'Analytics',
    path: '/analytics',
    icon: ChartPie,
  },
]

function Sidebar({ onNavigate }) {
  return (
    <aside className="sidebar" id="main-sidebar">
      <div className="brand">
        <div className="brand-icon">
          <ChartNoAxesCombined size={24} />
        </div>

        <span className="logo">FinSight</span>
      </div>

      <nav aria-label="Main navigation">
        <p className="nav-label">Menu</p>

        {navigationItems.map(({ name, path, icon: Icon }) => (
          <NavLink
            key={path}
            to={path}
            end
            onClick={onNavigate}
            className={({ isActive }) =>
              isActive ? 'nav-link active' : 'nav-link'
            }
          >
            <Icon size={20} strokeWidth={1.8} />
            <span>{name}</span>
          </NavLink>
        ))}
      </nav>

      <div className="sidebar-footer">
        <span>FinSight</span>
        <p>Portfolio Analytics</p>
      </div>
    </aside>
  )
}

export default Sidebar