import { useEffect, useState, useRef } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import { Sparkles, X, Loader, Brain, Users, Package, GitMerge, BookOpen, Lightbulb, Layers } from 'lucide-react'
import useRecommendationStore from '../../stores/recommendationStore'
import useAuthStore from '../../stores/authStore'
import { getUserActivity } from '../../api/analytics'
import RecommendationCard from '../../components/products/RecommendationCard'
import { SkeletonRow } from '../../components/shared/SkeletonCard'

const METHODS = [
  { key: 'user-based', label: 'User-Based CF',   icon: <Users size={16} />,    desc: 'Users with similar taste to you',    color: '#3B82F6' },
  { key: 'item-based', label: 'Item-Based CF',   icon: <Package size={16} />,  desc: 'Items similar to ones you loved',    color: '#06B6D4' },
  { key: 'svd',        label: 'SVD Matrix',      icon: <Layers size={16} />,   desc: 'Matrix factorization of preferences', color: '#10B981' },
  { key: 'ncf',        label: 'Neural CF',       icon: <Brain size={16} />,    desc: 'Deep learning taste prediction',     color: '#8B5CF6' },
  { key: 'tfidf',      label: 'Content-Based',   icon: <BookOpen size={16} />, desc: 'Product features & descriptions',    color: '#F59E0B' },
  { key: 'knowledge',  label: 'Knowledge-Based', icon: <Lightbulb size={16} />,desc: 'Your budget & category rules',       color: '#EC4899' },
  { key: 'hybrid',     label: 'Hybrid AI',       icon: <GitMerge size={16} />, desc: 'All algorithms blended together',    color: null, gradient: true },
]

function useCountUp(target, duration = 1200) {
  const [value, setValue] = useState(0)
  const startedRef = useRef(false)

  const start = () => {
    if (startedRef.current || !target) return
    startedRef.current = true
    const start = Date.now()
    const tick = () => {
      const elapsed = Date.now() - start
      const progress = Math.min(elapsed / duration, 1)
      const eased = 1 - Math.pow(1 - progress, 3)
      setValue(Math.round(eased * target))
      if (progress < 1) requestAnimationFrame(tick)
    }
    requestAnimationFrame(tick)
  }

  return [value, start]
}

function StatCard({ label, value, suffix = '', icon, color, delay }) {
  const [displayed, startCount] = useCountUp(value)

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay }}
      onViewportEnter={startCount}
      className="card"
      style={{ padding: '24px', display: 'flex', alignItems: 'center', gap: '16px' }}
    >
      <div style={{
        width: 48, height: 48,
        borderRadius: '14px',
        background: `${color}18`,
        display: 'flex', alignItems: 'center', justifyContent: 'center',
        color,
      }}>
        {icon}
      </div>
      <div>
        <p style={{ fontSize: '28px', fontWeight: 800, letterSpacing: '-0.03em', color: 'var(--text-primary)' }}>
          {displayed}{suffix}
        </p>
        <p style={{ fontSize: '13px', color: 'var(--text-muted)', fontWeight: 500 }}>{label}</p>
      </div>
    </motion.div>
  )
}

function ExplanationModal({ method, items, onClose }) {
  const { explanation, explanationLoading, streamExplanation, clearExplanation } = useRecommendationStore()
  const productIds = items?.slice(0, 3).map(i => i.product.id) || []

  useEffect(() => {
    if (productIds.length) streamExplanation(method, productIds)
    return () => clearExplanation()
  }, [])

  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      exit={{ opacity: 0 }}
      style={{
        position: 'fixed', inset: 0, zIndex: 2000,
        background: 'rgba(15,23,42,0.65)',
        backdropFilter: 'blur(10px)',
        display: 'flex', alignItems: 'center', justifyContent: 'center',
        padding: '24px',
      }}
      onClick={e => { if (e.target === e.currentTarget) onClose() }}
    >
      <motion.div
        initial={{ scale: 0.9, y: 24 }}
        animate={{ scale: 1, y: 0 }}
        exit={{ scale: 0.9, y: 24 }}
        style={{
          background: 'var(--bg-primary)',
          borderRadius: 'var(--radius-xl)',
          padding: '36px',
          maxWidth: '580px',
          width: '100%',
          boxShadow: '0 30px 60px rgba(0,0,0,0.3)',
          border: '1px solid var(--border)',
          maxHeight: '80vh',
          overflow: 'auto',
        }}
      >
        <div style={{ display: 'flex', alignItems: 'flex-start', justifyContent: 'space-between', marginBottom: '24px' }}>
          <div>
            <div style={{ display: 'flex', alignItems: 'center', gap: '10px', marginBottom: '6px' }}>
              <div style={{ width: 32, height: 32, borderRadius: '10px', background: 'var(--gradient)', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
                <Sparkles size={15} color="white" />
              </div>
              <h3 style={{ fontSize: '16px', fontWeight: 700 }}>AI Explanation</h3>
            </div>
            <p style={{ fontSize: '13px', color: 'var(--text-muted)' }}>Why these products were recommended for you</p>
          </div>
          <button onClick={onClose} style={{ padding: '8px', borderRadius: '8px', background: 'var(--bg-tertiary)', border: 'none', cursor: 'pointer', flexShrink: 0 }}>
            <X size={16} color="var(--text-muted)" />
          </button>
        </div>

        <div style={{
          minHeight: '150px',
          padding: '20px',
          background: 'var(--bg-secondary)',
          borderRadius: 'var(--radius-md)',
          border: '1px solid var(--border)',
          fontSize: '15px',
          lineHeight: 1.75,
          color: 'var(--text-secondary)',
          position: 'relative',
        }}>
          {explanation || (
            <div style={{ display: 'flex', alignItems: 'center', gap: '10px', color: 'var(--text-muted)' }}>
              <Loader size={16} style={{ animation: 'spin 1s linear infinite' }} />
              <span>Generating explanation…</span>
            </div>
          )}
          {explanationLoading && explanation && (
            <span className="cursor" style={{ display: 'inline' }} />
          )}
        </div>
      </motion.div>
    </motion.div>
  )
}

export default function Dashboard() {
  const user = useAuthStore(s => s.user)
  const { byMethod, loading, fetchAll } = useRecommendationStore()
  const [activity, setActivity] = useState(null)
  const [explainModal, setExplainModal] = useState(null)

  useEffect(() => {
    fetchAll(8)
    getUserActivity().then(({ data }) => setActivity(data)).catch(() => {})
  }, [fetchAll])

  const displayName = user?.display_name || 'there'

  return (
    <div style={{ minHeight: '100vh', background: 'var(--bg-secondary)' }}>
      {/* Header */}
      <div style={{
        background: 'linear-gradient(135deg, #F8FAFF 0%, #F0EDFF 100%)',
        borderBottom: '1px solid var(--border)',
        padding: '40px 0 32px',
      }}>
        <div className="container">
          <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }}>
            <p style={{ fontSize: '13px', color: 'var(--color-primary)', fontWeight: 600, marginBottom: '6px' }}>
              PERSONALIZED FOR YOU
            </p>
            <h1 style={{ fontSize: '36px', fontWeight: 900, letterSpacing: '-0.03em', marginBottom: '6px' }}>
              Hey {displayName}
            </h1>
            <p style={{ color: 'var(--text-muted)', fontSize: '15px' }}>
              Your dashboard — 7 algorithms, one personalized experience
            </p>
          </motion.div>
        </div>
      </div>

      <div className="container" style={{ padding: '32px 24px' }}>
        {/* Stats */}
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: '16px', marginBottom: '40px' }}>
          <StatCard label="Products Rated" value={activity?.ratings_count || 0} icon={<Package size={22} />} color="#6366F1" delay={0} />
          <StatCard label="Categories Explored" value={activity?.unique_categories || 0} icon={<Layers size={22} />} color="#8B5CF6" delay={0.1} />
          <StatCard label="Your Avg Rating" value={Math.round((activity?.avg_rating || 0) * 10) / 10} suffix="/5" icon={<Users size={22} />} color="#EC4899" delay={0.2} />
        </div>

        {/* Method sections */}
        {METHODS.map((method, mi) => {
          const batch = byMethod[method.key]
          const isLoading = loading[method.key]
          const items = batch?.items || []

          return (
            <motion.section
              key={method.key}
              initial={{ opacity: 0, y: 30 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.5, delay: mi * 0.05 }}
              style={{ marginBottom: '44px' }}
            >
              {/* Method header */}
              <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: '18px' }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
                  <div style={{
                    width: 36, height: 36,
                    borderRadius: '10px',
                    background: method.gradient ? 'var(--gradient)' : `${method.color}18`,
                    color: method.gradient ? 'white' : method.color,
                    display: 'flex', alignItems: 'center', justifyContent: 'center',
                  }}>
                    {method.icon}
                  </div>
                  <div>
                    <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                      <h2 style={{ fontSize: '16px', fontWeight: 700, color: 'var(--text-primary)' }}>{method.label}</h2>
                      <span style={{
                        fontSize: '10px', fontWeight: 700, padding: '2px 8px',
                        borderRadius: 'var(--radius-full)',
                        background: method.gradient ? 'var(--gradient)' : `${method.color}18`,
                        color: method.gradient ? 'white' : method.color,
                        textTransform: 'uppercase', letterSpacing: '0.05em',
                      }}>
                        {items.length} picks
                      </span>
                    </div>
                    <p style={{ fontSize: '12px', color: 'var(--text-muted)', marginTop: '1px' }}>{method.desc}</p>
                  </div>
                </div>

                <motion.button
                  whileHover={{ scale: 1.03 }}
                  whileTap={{ scale: 0.97 }}
                  onClick={() => setExplainModal(method.key)}
                  disabled={!items.length}
                  style={{
                    display: 'flex', alignItems: 'center', gap: '6px',
                    padding: '8px 16px',
                    borderRadius: 'var(--radius-full)',
                    background: 'rgba(99,102,241,0.08)',
                    border: '1px solid rgba(99,102,241,0.2)',
                    color: 'var(--color-primary)',
                    fontSize: '12px', fontWeight: 600,
                    cursor: items.length ? 'pointer' : 'not-allowed',
                    opacity: items.length ? 1 : 0.5,
                  }}
                >
                  <Sparkles size={12} /> Explain with AI
                </motion.button>
              </div>

              {/* Cards row */}
              {isLoading || !batch ? (
                <SkeletonRow count={5} />
              ) : items.length === 0 ? (
                <div style={{
                  padding: '32px',
                  border: '1.5px dashed var(--border)',
                  borderRadius: 'var(--radius-lg)',
                  textAlign: 'center',
                  color: 'var(--text-muted)',
                  fontSize: '14px',
                }}>
                  Not enough data yet — rate a few more products to unlock this algorithm
                </div>
              ) : (
                <div className="scroll-x" style={{ paddingBottom: '12px' }}>
                  {items.map((item, i) => (
                    <RecommendationCard key={item.product.id} item={item} method={method.key} index={i} />
                  ))}
                </div>
              )}
            </motion.section>
          )
        })}
      </div>

      <AnimatePresence>
        {explainModal && (
          <ExplanationModal
            method={explainModal}
            items={byMethod[explainModal]?.items}
            onClose={() => setExplainModal(null)}
          />
        )}
      </AnimatePresence>

      <style>{`@keyframes spin { to { transform: rotate(360deg); } }`}</style>
    </div>
  )
}
