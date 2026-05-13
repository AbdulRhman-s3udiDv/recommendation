import { useEffect } from 'react'
import { Link, useLocation, useNavigate } from 'react-router-dom'
import { motion } from 'framer-motion'
import { Sparkles, LayoutDashboard, BarChart3, LogOut, ShoppingCart, ClipboardList } from 'lucide-react'
import useAuthStore from '../../stores/authStore'
import useCartStore from '../../stores/cartStore'

const navLinks = [
  { to: '/',          label: 'Home',      icon: null },
  { to: '/dashboard', label: 'Dashboard', icon: <LayoutDashboard size={16} /> },
  { to: '/analytics', label: 'Analytics', icon: <BarChart3 size={16} /> },
  { to: '/orders',    label: 'Orders',    icon: <ClipboardList size={16} /> },
]

export default function Navbar() {
  const location = useLocation()
  const navigate = useNavigate()
  const { user, logout } = useAuthStore()
  const { itemCount, fetchCart } = useCartStore()

  useEffect(() => {
    if (user) fetchCart()
  }, [user])

  const handleLogout = () => {
    logout()
    navigate('/login')
  }

  const initials = user?.display_name
    ? user.display_name.split(' ').map(n => n[0]).join('').toUpperCase().slice(0, 2)
    : 'U'

  return (
    <motion.nav
      initial={{ y: -80, opacity: 0 }}
      animate={{ y: 0, opacity: 1 }}
      transition={{ type: 'spring', stiffness: 300, damping: 30 }}
      style={{
        position: 'fixed', top: 0, left: 0, right: 0, zIndex: 1000,
        height: '72px', display: 'flex', alignItems: 'center', padding: '0 32px',
        background: 'rgba(255,255,255,0.88)', backdropFilter: 'blur(16px)',
        WebkitBackdropFilter: 'blur(16px)',
        borderBottom: '1px solid rgba(226,232,240,0.8)',
        boxShadow: '0 1px 20px rgba(0,0,0,0.05)',
      }}
    >
      {/* Logo */}
      <Link to="/" style={{ display: 'flex', alignItems: 'center', gap: '10px', marginRight: '40px' }}>
        <div style={{ width: 36, height: 36, borderRadius: '10px', background: 'var(--gradient)', display: 'flex', alignItems: 'center', justifyContent: 'center', boxShadow: '0 4px 12px rgba(99,102,241,0.4)' }}>
          <Sparkles size={18} color="white" />
        </div>
        <span style={{ fontSize: '18px', fontWeight: 800, letterSpacing: '-0.02em' }}>
          <span className="gradient-text">Reco</span>
          <span style={{ color: 'var(--text-primary)' }}>AI</span>
        </span>
      </Link>

      {/* Nav Links */}
      <div style={{ display: 'flex', alignItems: 'center', gap: '4px', flex: 1 }}>
        {navLinks.map(({ to, label, icon }) => {
          const isActive = location.pathname === to
          return (
            <Link key={to} to={to}>
              <motion.div
                whileHover={{ scale: 1.03 }} whileTap={{ scale: 0.97 }}
                style={{
                  display: 'flex', alignItems: 'center', gap: '6px',
                  padding: '8px 16px', borderRadius: 'var(--radius-md)',
                  fontSize: '14px', fontWeight: isActive ? 600 : 500,
                  color: isActive ? 'var(--color-primary)' : 'var(--text-muted)',
                  background: isActive ? 'rgba(99,102,241,0.08)' : 'transparent',
                  transition: 'var(--transition)', position: 'relative',
                }}
              >
                {icon}{label}
                {isActive && (
                  <motion.div layoutId="nav-indicator" style={{ position: 'absolute', bottom: '-1px', left: '50%', transform: 'translateX(-50%)', width: '20px', height: '2px', borderRadius: '2px', background: 'var(--gradient)' }} />
                )}
              </motion.div>
            </Link>
          )
        })}
      </div>

      {/* Right: Cart + User */}
      <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
        {/* Cart icon */}
        <Link to="/cart">
          <motion.div
            whileHover={{ scale: 1.05 }} whileTap={{ scale: 0.95 }}
            style={{ position: 'relative', padding: '8px', borderRadius: 'var(--radius-md)', background: location.pathname === '/cart' ? 'rgba(99,102,241,0.08)' : 'transparent', cursor: 'pointer' }}
          >
            <ShoppingCart size={20} color={location.pathname === '/cart' ? 'var(--color-primary)' : 'var(--text-muted)'} />
            {itemCount > 0 && (
              <motion.div
                initial={{ scale: 0 }} animate={{ scale: 1 }}
                style={{
                  position: 'absolute', top: 2, right: 2,
                  width: 16, height: 16, borderRadius: '50%',
                  background: 'var(--gradient)', color: 'white',
                  fontSize: '9px', fontWeight: 800,
                  display: 'flex', alignItems: 'center', justifyContent: 'center',
                }}
              >
                {itemCount > 9 ? '9+' : itemCount}
              </motion.div>
            )}
          </motion.div>
        </Link>

        {/* User info */}
        <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
          <div style={{ width: 36, height: 36, borderRadius: '50%', background: 'var(--gradient)', display: 'flex', alignItems: 'center', justifyContent: 'center', color: 'white', fontSize: '13px', fontWeight: 700, boxShadow: '0 2px 8px rgba(99,102,241,0.3)' }}>
            {initials}
          </div>
          <div style={{ display: 'flex', flexDirection: 'column' }}>
            <span style={{ fontSize: '13px', fontWeight: 600, color: 'var(--text-primary)', lineHeight: 1.2 }}>
              {user?.display_name || 'User'}
            </span>
            <span style={{ fontSize: '11px', color: 'var(--text-muted)' }}>{user?.email}</span>
          </div>
        </div>

        <motion.button
          whileHover={{ scale: 1.05 }} whileTap={{ scale: 0.95 }}
          onClick={handleLogout}
          style={{ display: 'flex', alignItems: 'center', gap: '6px', padding: '8px 14px', borderRadius: 'var(--radius-md)', fontSize: '13px', fontWeight: 500, color: 'var(--text-muted)', background: 'var(--bg-tertiary)', border: '1px solid var(--border)', cursor: 'pointer' }}
        >
          <LogOut size={14} />Logout
        </motion.button>
      </div>
    </motion.nav>
  )
}
