import { useEffect } from 'react'
import { Routes, Route, Navigate, useLocation } from 'react-router-dom'
import useAuthStore from './stores/authStore'
import Navbar from './components/layout/Navbar'
import Home from './pages/Home'
import Dashboard from './pages/Dashboard'
import Analytics from './pages/Analytics'
import Onboarding from './pages/Onboarding'
import Login from './pages/Auth/Login'
import Register from './pages/Auth/Register'
import Cart from './pages/Cart'
import Orders from './pages/Orders'
import ProductDetail from './pages/ProductDetail'

function AuthGuard({ children }) {
  const { isAuthenticated, user } = useAuthStore()
  const location = useLocation()

  if (!isAuthenticated) return <Navigate to="/login" state={{ from: location }} replace />
  if (user && !user.onboarding_complete && location.pathname !== '/onboarding') {
    return <Navigate to="/onboarding" replace />
  }
  return children
}

function ProtectedLayout({ children }) {
  return (
    <div style={{ minHeight: '100vh', background: 'var(--bg-secondary)' }}>
      <Navbar />
      <main style={{ paddingTop: '72px' }}>{children}</main>
    </div>
  )
}

export default function App() {
  const hydrate = useAuthStore(s => s.hydrate)

  useEffect(() => { hydrate() }, [hydrate])

  return (
    <Routes>
      <Route path="/login" element={<Login />} />
      <Route path="/register" element={<Register />} />
      <Route path="/onboarding" element={<AuthGuard><Onboarding /></AuthGuard>} />
      <Route path="/" element={<AuthGuard><ProtectedLayout><Home /></ProtectedLayout></AuthGuard>} />
      <Route path="/dashboard" element={<AuthGuard><ProtectedLayout><Dashboard /></ProtectedLayout></AuthGuard>} />
      <Route path="/analytics" element={<AuthGuard><ProtectedLayout><Analytics /></ProtectedLayout></AuthGuard>} />
      <Route path="/cart" element={<AuthGuard><ProtectedLayout><Cart /></ProtectedLayout></AuthGuard>} />
      <Route path="/orders" element={<AuthGuard><ProtectedLayout><Orders /></ProtectedLayout></AuthGuard>} />
      <Route path="/product/:id" element={<AuthGuard><ProtectedLayout><ProductDetail /></ProtectedLayout></AuthGuard>} />
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  )
}
