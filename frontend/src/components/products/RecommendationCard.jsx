import { useState } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import { Sparkles, X, Loader, CheckCircle } from 'lucide-react'
import StarRating from '../shared/StarRating'
import { submitRating } from '../../api/ratings'
import useRecommendationStore from '../../stores/recommendationStore'

const CATEGORY_IMAGES = {
  1: 'https://images.unsplash.com/photo-1498049794561-7780e7231661?auto=format&fit=crop&w=480&q=80',
  2: 'https://images.unsplash.com/photo-1445205170230-053b83016050?auto=format&fit=crop&w=480&q=80',
  3: 'https://images.unsplash.com/photo-1495446815901-a7297e633e8d?auto=format&fit=crop&w=480&q=80',
  4: 'https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?auto=format&fit=crop&w=480&q=80',
  5: 'https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?auto=format&fit=crop&w=480&q=80',
  6: 'https://images.unsplash.com/photo-1596462502278-27bfdc403348?auto=format&fit=crop&w=480&q=80',
  7: 'https://images.unsplash.com/photo-1558060370-d644479cb6f7?auto=format&fit=crop&w=480&q=80',
  8: 'https://images.unsplash.com/photo-1492144534655-ae79c964c9d7?auto=format&fit=crop&w=480&q=80',
}

function getCategoryImage(categoryId) {
  return CATEGORY_IMAGES[(categoryId - 1) % 8 + 1] || CATEGORY_IMAGES[1]
}

const METHOD_CONFIG = {
  'user-based': { label: 'User-Based CF', color: '#3B82F6', bg: 'rgba(59,130,246,0.1)' },
  'item-based': { label: 'Item-Based CF', color: '#06B6D4', bg: 'rgba(6,182,212,0.1)' },
  svd:          { label: 'SVD',           color: '#10B981', bg: 'rgba(16,185,129,0.1)' },
  ncf:          { label: 'NCF',           color: '#8B5CF6', bg: 'rgba(139,92,246,0.1)' },
  tfidf:        { label: 'Content-Based', color: '#F59E0B', bg: 'rgba(245,158,11,0.1)' },
  knowledge:    { label: 'Knowledge',     color: '#EC4899', bg: 'rgba(236,72,153,0.1)' },
  hybrid:       { label: 'Hybrid AI',     color: null,      bg: 'rgba(99,102,241,0.08)', gradient: true },
}

function ExplanationModal({ method, product, onClose }) {
  const { explanation, explanationLoading, streamExplanation, clearExplanation } = useRecommendationStore()

  const handleExplain = () => {
    streamExplanation(method, [product.id])
  }

  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      exit={{ opacity: 0 }}
      style={{
        position: 'fixed', inset: 0, zIndex: 2000,
        background: 'rgba(15,23,42,0.6)',
        backdropFilter: 'blur(8px)',
        display: 'flex', alignItems: 'center', justifyContent: 'center',
        padding: '24px',
      }}
      onClick={e => { if (e.target === e.currentTarget) { clearExplanation(); onClose() } }}
    >
      <motion.div
        initial={{ scale: 0.92, y: 20 }}
        animate={{ scale: 1, y: 0 }}
        exit={{ scale: 0.92, y: 20 }}
        style={{
          background: 'var(--bg-primary)',
          borderRadius: 'var(--radius-xl)',
          padding: '32px',
          maxWidth: '560px',
          width: '100%',
          boxShadow: '0 25px 50px rgba(0,0,0,0.25)',
          border: '1px solid var(--border)',
        }}
      >
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: '20px' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
            <div style={{
              width: 36, height: 36, borderRadius: 'var(--radius-md)',
              background: 'var(--gradient)',
              display: 'flex', alignItems: 'center', justifyContent: 'center',
            }}>
              <Sparkles size={16} color="white" />
            </div>
            <h3 style={{ fontSize: '16px', fontWeight: 700 }}>AI Explanation</h3>
          </div>
          <button onClick={() => { clearExplanation(); onClose() }}
            style={{ padding: '6px', borderRadius: '8px', background: 'var(--bg-tertiary)', border: 'none', cursor: 'pointer' }}>
            <X size={16} color="var(--text-muted)" />
          </button>
        </div>

        <div style={{
          padding: '16px', background: 'var(--bg-secondary)',
          borderRadius: 'var(--radius-md)', marginBottom: '16px', border: '1px solid var(--border)',
        }}>
          <p style={{ fontSize: '13px', fontWeight: 600, color: 'var(--text-muted)', marginBottom: '4px' }}>Product</p>
          <p style={{ fontSize: '14px', fontWeight: 600, color: 'var(--text-primary)' }}>{product.name}</p>
        </div>

        {!explanation && !explanationLoading && (
          <motion.button
            whileHover={{ scale: 1.02 }} whileTap={{ scale: 0.98 }}
            onClick={handleExplain}
            className="btn btn-primary"
            style={{ width: '100%', padding: '12px' }}
          >
            <Sparkles size={16} /> Generate AI Explanation
          </motion.button>
        )}

        {(explanation || explanationLoading) && (
          <div style={{
            minHeight: '120px', padding: '16px',
            background: 'rgba(99,102,241,0.04)',
            borderRadius: 'var(--radius-md)',
            border: '1px solid rgba(99,102,241,0.15)',
            fontSize: '14px', lineHeight: 1.7, color: 'var(--text-secondary)',
          }}>
            {explanation}
            {explanationLoading && (
              <span style={{ display: 'inline-flex', alignItems: 'center', gap: '6px', color: 'var(--color-primary)', marginLeft: '4px' }}>
                <Loader size={12} style={{ animation: 'spin 1s linear infinite' }} />
              </span>
            )}
          </div>
        )}
      </motion.div>
    </motion.div>
  )
}

export default function RecommendationCard({ item, method, index = 0 }) {
  const [showModal, setShowModal] = useState(false)
  const [rated, setRated] = useState(false)
  const [userRating, setUserRating] = useState(0)
  const [imgError, setImgError] = useState(false)
  const config = METHOD_CONFIG[method] || METHOD_CONFIG['hybrid']
  const { product, score, reasoning } = item

  const handleRate = async (star) => {
    try {
      await submitRating(product.id, star)
      setUserRating(star)
      setRated(true)
    } catch {}
  }

  const imageSrc = (!imgError && product.image_url)
    ? product.image_url
    : getCategoryImage(product.category_id || 1)

  return (
    <>
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        whileInView={{ opacity: 1, y: 0 }}
        viewport={{ once: true }}
        transition={{ delay: index * 0.08, duration: 0.5, ease: [0.22, 1, 0.36, 1] }}
        whileHover={{ y: -4, boxShadow: '0 16px 40px rgba(99,102,241,0.14)' }}
        style={{
          background: 'var(--bg-primary)',
          border: '1px solid var(--border)',
          borderRadius: 'var(--radius-lg)',
          overflow: 'hidden',
          width: 240, flexShrink: 0,
          boxShadow: 'var(--shadow-sm)',
          cursor: 'pointer',
          position: 'relative',
        }}
      >
        {/* Method Badge */}
        <div style={{
          position: 'absolute', top: 10, left: 10, zIndex: 2,
          background: config.gradient ? 'var(--gradient)' : config.bg,
          color: config.gradient ? 'white' : config.color,
          padding: '3px 10px', borderRadius: 'var(--radius-full)',
          fontSize: '10px', fontWeight: 700, letterSpacing: '0.04em', textTransform: 'uppercase',
        }}>
          {config.label}
        </div>

        {/* Image */}
        <div style={{ height: 150, overflow: 'hidden', position: 'relative' }}>
          <img
            src={imageSrc}
            alt={product.name}
            onError={() => setImgError(true)}
            style={{ width: '100%', height: '100%', objectFit: 'cover', display: 'block' }}
          />
        </div>

        {/* Score bar */}
        <div style={{ padding: '0 12px', marginTop: '2px' }}>
          <div style={{ height: 3, background: 'var(--border)', borderRadius: 3, overflow: 'hidden' }}>
            <motion.div
              initial={{ width: 0 }}
              whileInView={{ width: `${Math.round((score || 0) * 100)}%` }}
              viewport={{ once: true }}
              transition={{ delay: 0.3, duration: 0.8, ease: 'easeOut' }}
              style={{ height: '100%', background: config.gradient ? 'var(--gradient)' : config.color, borderRadius: 3 }}
            />
          </div>
        </div>

        {/* Body */}
        <div style={{ padding: '10px 12px 12px' }}>
          <h4 style={{
            fontSize: '13px', fontWeight: 600, color: 'var(--text-primary)',
            marginBottom: '6px', lineHeight: 1.4,
            display: '-webkit-box', WebkitLineClamp: 2, WebkitBoxOrient: 'vertical', overflow: 'hidden',
          }}>
            {product.name}
          </h4>

          <div style={{ marginBottom: '8px' }}>
            <span style={{ fontSize: '16px', fontWeight: 800 }} className="gradient-text">
              ${Number(product.price).toLocaleString()}
            </span>
          </div>

          <p style={{
            fontSize: '11px', color: 'var(--text-muted)', fontStyle: 'italic', lineHeight: 1.5,
            background: 'var(--bg-secondary)', padding: '8px 10px', borderRadius: '8px',
            borderLeft: `3px solid ${config.color || '#6366F1'}`, marginBottom: '10px',
          }}>
            "{reasoning}"
          </p>

          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
            {!rated
              ? <StarRating value={userRating} onRate={handleRate} size={13} />
              : <span style={{ display: 'flex', alignItems: 'center', gap: '4px', fontSize: '12px', color: 'var(--color-success)' }}>
                  <CheckCircle size={13} /> Rated {userRating}/5
                </span>
            }
            <motion.button
              whileHover={{ scale: 1.05 }} whileTap={{ scale: 0.95 }}
              onClick={() => setShowModal(true)}
              style={{
                display: 'flex', alignItems: 'center', gap: '4px',
                padding: '4px 10px', borderRadius: 'var(--radius-full)',
                background: 'rgba(99,102,241,0.08)', color: 'var(--color-primary)',
                fontSize: '11px', fontWeight: 600,
                border: '1px solid rgba(99,102,241,0.2)', cursor: 'pointer',
              }}
            >
              <Sparkles size={11} /> Explain
            </motion.button>
          </div>
        </div>
      </motion.div>

      <AnimatePresence>
        {showModal && (
          <ExplanationModal method={method} product={product} onClose={() => setShowModal(false)} />
        )}
      </AnimatePresence>
    </>
  )
}
