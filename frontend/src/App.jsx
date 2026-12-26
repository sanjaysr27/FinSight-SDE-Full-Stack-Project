import { Routes, Route, Navigate } from 'react-router'

import AppLayout from './layouts/AppLayout.jsx'

import Dashboard from './pages/Dashboard.jsx'
import Portfolios from './pages/Portfolios.jsx'
import Analytics from './pages/Analytics.jsx'

function App() {
  return (
    <Routes>
      <Route path="/" element={<AppLayout />}>
        <Route index element={<Dashboard />} />

        <Route
          path="portfolios"
          element={<Portfolios />}
        />

        <Route
          path="analytics"
          element={<Analytics />}
        />

        <Route
          path="*"
          element={<Navigate to="/" replace />}
        />
      </Route>
    </Routes>
  )
}

export default App