import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { motion, AnimatePresence } from 'framer-motion'
import { Eye, EyeOff, Sparkles, ArrowRight, Smartphone, ShoppingBag, BookOpen, Paintbrush, Gamepad2 } from 'lucide-react'
import useAuthStore from '../../stores/authStore'

const floatingCards = [
  { Icon: Smartphone,   label: 'Electronics', x: '10%', y: '20%', delay: 0 },
  { Icon: ShoppingBag,  label: 'Nike Air Max', x: '65%', y: '15%', delay: 0.5 },
  { Icon: BookOpen,     label: 'Best Seller',  x: '15%', y: '65%', delay: 1 },
  { Icon: Paintbrush,   label: 'Beauty',       x: '70%', y: '65%', delay: 1.5 },
  { Icon: Gamepad2,     label: 'Gaming',       x: '40%', y: '75%', delay: 0.8 },
]

export default function Login() {
  const navigate = useNavigate()
  const { login, isLoading, error } = useAuthStore()
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [showPassword, setShowPassword] = useState(false)
  const [shake, setShake] = useState(false)

  const handleSubmit = async (e) => {
    e.preventDefault()
    try {
      const user = await login(email, password)
      navigate(user.onboarding_complete ? '/' : '/onboarding')
    } catch {
      setShake(true)
      setTimeout(() => setShake(false), 600)
    }
  }

  return (
    <div style={{ display: 'flex', minHeight: '100vh' }}>
      {/* Left — hero */}
      <div style={{
        flex: '0 0 58%',
        background: 'var(--gradient)',
        position: 'relative',
        overflow: 'hidden',
        display: 'flex',
        flexDirection: 'column',
        alignItems: 'center',
        justifyContent: 'center',
        padding: '60px',
      }}>
        {/* Glow blobs */}
        <div style={{ position: 'absolute', width: 400, height: 400, borderRadius: '50%', background: 'rgba(255,255,255,0.08)', top: -100, left: -100, filter: 'blur(60px)' }} />
        <div style={{ position: 'absolute', width: 300, height: 300, borderRadius: '50%', background: 'rgba(255,255,255,0.06)', bottom: -80, right: -80, filter: 'blur(60px)' }} />

        {/* Floating product cards */}
        {floatingCards.map((card, i) => (
          <motion.div
            key={i}
            initial={{ opacity: 0, scale: 0.8 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ delay: card.delay, duration: 0.6 }}
            style={{
              position: 'absolute',
              left: card.x, top: card.y,
              background: 'rgba(255,255,255,0.15)',
              backdropFilter: 'blur(12px)',
              border: '1px solid rgba(255,255,255,0.25)',
              borderRadius: '16px',
              padding: '14px 18px',
              display: 'flex', alignItems: 'center', gap: '10px',
              animation: `float ${5 + i}s ease-in-out infinite`,
              animationDelay: `${-i * 1.2}s`,
              cursor: 'default',
            }}
          >
            <card.Icon size={22} color="white" />
            <span style={{ fontSize: '13px', fontWeight: 600, color: 'white' }}>{card.label}</span>
          </motion.div>
        ))}

        <motion.div
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8 }}
          style={{ textAlign: 'center', position: 'relative', zIndex: 1 }}
        >
          <div style={{
            width: 64, height: 64,
            background: 'rgba(255,255,255,0.2)',
            borderRadius: '20px',
            display: 'flex', alignItems: 'center', justifyContent: 'center',
            margin: '0 auto 24px',
            backdropFilter: 'blur(8px)',
          }}>
            <Sparkles size={30} color="white" />
          </div>
          <h1 style={{ fontSize: '42px', fontWeight: 900, color: 'white', lineHeight: 1.1, marginBottom: '16px', letterSpacing: '-0.03em' }}>
            AI-Powered<br />Recommendations
          </h1>
          <p style={{ fontSize: '16px', color: 'rgba(255,255,255,0.8)', maxWidth: '380px', lineHeight: 1.6 }}>
            Discover products tailored to your unique taste using 7 advanced machine learning algorithms.
          </p>
        </motion.div>
      </div>

      {/* Right — form */}
      <motion.div
        initial={{ opacity: 0, x: 40 }}
        animate={{ opacity: 1, x: 0 }}
        transition={{ duration: 0.5 }}
        style={{
          flex: 1,
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          padding: '60px 48px',
          background: 'var(--bg-primary)',
        }}
      >
        <div style={{ width: '100%', maxWidth: '380px' }}>
          <div style={{ marginBottom: '36px' }}>
            <h2 style={{ fontSize: '28px', fontWeight: 800, color: 'var(--text-primary)', marginBottom: '8px', letterSpacing: '-0.02em' }}>
              Welcome back
            </h2>
            <p style={{ fontSize: '15px', color: 'var(--text-muted)' }}>
              Sign in to your RecoAI account
            </p>
          </div>

          <motion.form
            animate={shake ? { x: [-8, 8, -8, 8, 0] } : {}}
            transition={{ duration: 0.4 }}
            onSubmit={handleSubmit}
            style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}
          >
            <div>
              <label style={{ display: 'block', fontSize: '13px', fontWeight: 600, color: 'var(--text-secondary)', marginBottom: '6px' }}>
                Email address
              </label>
              <input
                type="email"
                value={email}
                onChange={e => setEmail(e.target.value)}
                className="input"
                placeholder="you@example.com"
                required
                autoFocus
              />
            </div>

            <div>
              <label style={{ display: 'block', fontSize: '13px', fontWeight: 600, color: 'var(--text-secondary)', marginBottom: '6px' }}>
                Password
              </label>
              <div style={{ position: 'relative' }}>
                <input
                  type={showPassword ? 'text' : 'password'}
                  value={password}
                  onChange={e => setPassword(e.target.value)}
                  className="input"
                  placeholder="••••••••"
                  required
                  style={{ paddingRight: '44px' }}
                />
                <button
                  type="button"
                  onClick={() => setShowPassword(!showPassword)}
                  style={{
                    position: 'absolute', right: '12px', top: '50%', transform: 'translateY(-50%)',
                    background: 'none', border: 'none', cursor: 'pointer', color: 'var(--text-muted)',
                  }}
                >
                  {showPassword ? <EyeOff size={16} /> : <Eye size={16} />}
                </button>
              </div>
            </div>

            <AnimatePresence>
              {error && (
                <motion.div
                  initial={{ opacity: 0, height: 0 }}
                  animate={{ opacity: 1, height: 'auto' }}
                  exit={{ opacity: 0, height: 0 }}
                  style={{
                    background: 'rgba(239,68,68,0.08)',
                    border: '1px solid rgba(239,68,68,0.25)',
                    borderRadius: 'var(--radius-sm)',
                    padding: '10px 14px',
                    fontSize: '13px',
                    color: 'var(--color-danger)',
                  }}
                >
                  {error}
                </motion.div>
              )}
            </AnimatePresence>

            <motion.button
              whileHover={{ scale: 1.01 }}
              whileTap={{ scale: 0.99 }}
              type="submit"
              disabled={isLoading}
              className="btn btn-primary"
              style={{ padding: '13px', fontSize: '15px', marginTop: '4px' }}
            >
              {isLoading ? 'Signing in…' : (
                <>Sign in <ArrowRight size={16} /></>
              )}
            </motion.button>
          </motion.form>

          <p style={{ marginTop: '24px', textAlign: 'center', fontSize: '14px', color: 'var(--text-muted)' }}>
            Don't have an account?{' '}
            <Link to="/register" style={{ color: 'var(--color-primary)', fontWeight: 600 }}>
              Create one
            </Link>
          </p>

          {/* Demo hint */}
          <div style={{
            marginTop: '32px',
            padding: '14px',
            background: 'rgba(99,102,241,0.06)',
            borderRadius: 'var(--radius-md)',
            border: '1px solid rgba(99,102,241,0.15)',
            fontSize: '12px',
            color: 'var(--text-muted)',
            lineHeight: 1.6,
          }}>
            <strong style={{ color: 'var(--color-primary)' }}>Demo:</strong> Use any seeded account —<br />
            <code>user1@demo.com</code> / <code>Password123!</code>
          </div>
        </div>
      </motion.div>
    </div>
  )
}
