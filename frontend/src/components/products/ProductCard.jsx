import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { motion } from 'framer-motion'
import { Star, ShoppingCart, Check } from 'lucide-react'
import StarRating from '../shared/StarRating'
import { submitRating } from '../../api/ratings'
import useCartStore from '../../stores/cartStore'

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

export default function ProductCard({ product, index = 0 }) {
  const navigate = useNavigate()
  const [userRating, setUserRating] = useState(0)
  const [rated, setRated] = useState(false)
  const [imgError, setImgError] = useState(false)
  const [addedToCart, setAddedToCart] = useState(false)
  const addItem = useCartStore(s => s.addItem)

  const handleRate = async (star) => {
    try {
      await submitRating(product.id, star)
      setUserRating(star)
      setRated(true)
    } catch {
      setUserRating(star)
      setRated(true)
    }
  }

  const handleAddToCart = async (e) => {
    e.stopPropagation()
    try {
      await addItem(product.id, 1)
      setAddedToCart(true)
      setTimeout(() => setAddedToCart(false), 2000)
    } catch {}
  }

  const imageSrc = (!imgError && product.image_url)
    ? product.image_url
    : CATEGORY_IMAGES[product.category_id] || CATEGORY_IMAGES[1]

  return (
    <motion.div
      initial={{ opacity: 0, y: 30 }}
      whileInView={{ opacity: 1, y: 0 }}
      viewport={{ once: true }}
      transition={{ delay: Math.min(index * 0.08, 0.5), duration: 0.5, ease: [0.22, 1, 0.36, 1] }}
      whileHover={{ y: -6, boxShadow: '0 20px 40px rgba(99,102,241,0.15)' }}
      onClick={() => navigate(`/product/${product.id}`)}
      style={{
        background: 'var(--bg-primary)',
        border: '1px solid var(--border)',
        borderRadius: 'var(--radius-lg)',
        overflow: 'hidden',
        cursor: 'pointer',
        boxShadow: 'var(--shadow-sm)',
      }}
    >
      {/* Image */}
      <div style={{ height: 180, position: 'relative', overflow: 'hidden' }}>
        <img
          src={imageSrc}
          alt={product.name}
          onError={() => setImgError(true)}
          style={{ width: '100%', height: '100%', objectFit: 'cover', display: 'block' }}
        />
        <div style={{
          position: 'absolute', top: 10, right: 10,
          background: 'rgba(255,255,255,0.95)',
          borderRadius: 'var(--radius-full)',
          padding: '4px 10px',
          display: 'flex', alignItems: 'center', gap: '4px',
          fontSize: '12px', fontWeight: 600,
          boxShadow: 'var(--shadow-sm)',
        }}>
          <Star size={11} fill="#F59E0B" color="#F59E0B" />
          {Number(product.avg_rating || 0).toFixed(1)}
        </div>
      </div>

      {/* Body */}
      <div style={{ padding: '16px' }}>
        {product.brand && (
          <span style={{
            display: 'inline-block',
            background: 'rgba(139,92,246,0.1)', color: 'var(--color-secondary)',
            padding: '2px 10px', borderRadius: 'var(--radius-full)',
            fontSize: '11px', fontWeight: 600, marginBottom: '8px',
          }}>
            {product.brand}
          </span>
        )}

        <h3 style={{
          fontSize: '14px', fontWeight: 600, color: 'var(--text-primary)',
          marginBottom: '8px', lineHeight: 1.4,
          display: '-webkit-box', WebkitLineClamp: 2,
          WebkitBoxOrient: 'vertical', overflow: 'hidden',
        }}>
          {product.name}
        </h3>

        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: '10px' }}>
          <span className="gradient-text" style={{ fontSize: '20px', fontWeight: 800, letterSpacing: '-0.02em' }}>
            ${Number(product.price).toLocaleString('en-US', { minimumFractionDigits: 0, maximumFractionDigits: 0 })}
          </span>
          <motion.button
            whileHover={{ scale: 1.08 }} whileTap={{ scale: 0.93 }}
            onClick={handleAddToCart}
            style={{
              display: 'flex', alignItems: 'center', gap: '5px',
              padding: '7px 12px', borderRadius: 'var(--radius-full)',
              background: addedToCart ? 'rgba(16,185,129,0.12)' : 'rgba(99,102,241,0.10)',
              border: `1.5px solid ${addedToCart ? 'rgba(16,185,129,0.4)' : 'rgba(99,102,241,0.3)'}`,
              color: addedToCart ? '#10B981' : 'var(--color-primary)',
              fontSize: '12px', fontWeight: 600, cursor: 'pointer',
              transition: 'all 0.2s',
            }}
          >
            {addedToCart ? <Check size={13} /> : <ShoppingCart size={13} />}
            {addedToCart ? 'Added' : 'Cart'}
          </motion.button>
        </div>

        <div style={{ display: 'flex', alignItems: 'center', gap: '8px', marginBottom: '10px' }}>
          <StarRating value={Math.round(product.avg_rating || 0)} readonly size={13} />
          <span style={{ fontSize: '12px', color: 'var(--text-muted)' }}>({product.rating_count || 0})</span>
        </div>

        {/* Always-visible rating section — stopPropagation so card click doesn't navigate */}
        <div
          onClick={e => e.stopPropagation()}
          style={{
            paddingTop: '10px', borderTop: '1px solid var(--border)',
            display: 'flex', alignItems: 'center', gap: '8px',
          }}
        >
          <span style={{ fontSize: '11px', color: 'var(--text-muted)', fontWeight: 500, flexShrink: 0 }}>
            {rated ? 'Rated!' : 'Rate:'}
          </span>
          {rated
            ? <StarRating value={userRating} readonly size={13} />
            : <StarRating value={userRating} onRate={handleRate} size={13} />
          }
        </div>
      </div>
    </motion.div>
  )
}
