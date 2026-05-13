import { useEffect, useState } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { motion } from 'framer-motion'
import { ArrowLeft, ShoppingCart, Check, Star, Tag, Package } from 'lucide-react'
import { getProduct } from '../../api/products'
import { getAlsoBought } from '../../api/cart'
import { submitRating } from '../../api/ratings'
import useCartStore from '../../stores/cartStore'
import StarRating from '../../components/shared/StarRating'
import RecommendationCard from '../../components/products/RecommendationCard'
import SkeletonCard from '../../components/shared/SkeletonCard'

const CATEGORY_IMAGES = {
  1: 'https://images.unsplash.com/photo-1498049794561-7780e7231661?auto=format&fit=crop&w=800&q=80',
  2: 'https://images.unsplash.com/photo-1445205170230-053b83016050?auto=format&fit=crop&w=800&q=80',
  3: 'https://images.unsplash.com/photo-1495446815901-a7297e633e8d?auto=format&fit=crop&w=800&q=80',
  4: 'https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?auto=format&fit=crop&w=800&q=80',
  5: 'https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?auto=format&fit=crop&w=800&q=80',
  6: 'https://images.unsplash.com/photo-1596462502278-27bfdc403348?auto=format&fit=crop&w=800&q=80',
  7: 'https://images.unsplash.com/photo-1558060370-d644479cb6f7?auto=format&fit=crop&w=800&q=80',
  8: 'https://images.unsplash.com/photo-1492144534655-ae79c964c9d7?auto=format&fit=crop&w=800&q=80',
}

export default function ProductDetail() {
  const { id } = useParams()
  const navigate = useNavigate()
  const addItem = useCartStore(s => s.addItem)

  const [product, setProduct]           = useState(null)
  const [loading, setLoading]           = useState(true)
  const [alsoBought, setAlsoBought]     = useState([])
  const [abLoading, setAbLoading]       = useState(true)
  const [imgError, setImgError]         = useState(false)
  const [addedToCart, setAddedToCart]   = useState(false)
  const [userRating, setUserRating]     = useState(0)
  const [rated, setRated]               = useState(false)

  useEffect(() => {
    const pid = parseInt(id)
    setLoading(true)
    setAbLoading(true)
    setProduct(null)
    setAlsoBought([])

    getProduct(pid)
      .then(({ data }) => {
        setProduct(data)
        setLoading(false)
        return getAlsoBought([pid])
      })
      .then(({ data }) => {
        setAlsoBought(data?.items || [])
      })
      .catch(() => {})
      .finally(() => setAbLoading(false))
  }, [id])

  const handleAddToCart = async () => {
    if (!product) return
    try {
      await addItem(product.id, 1)
      setAddedToCart(true)
      setTimeout(() => setAddedToCart(false), 2500)
    } catch {}
  }

  const handleRate = async (star) => {
    if (!product) return
    setUserRating(star)
    try {
      await submitRating(product.id, star)
    } catch {}
    setRated(true)
  }

  if (loading) {
    return (
      <div style={{ minHeight: '100vh', background: 'var(--bg-secondary)' }}>
        <div className="container" style={{ padding: '32px 24px' }}>
          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '40px' }}>
            <SkeletonCard height={460} />
            <div style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
              <SkeletonCard height={32} />
              <SkeletonCard height={64} />
              <SkeletonCard height={40} />
              <SkeletonCard height={120} />
              <SkeletonCard height={52} />
            </div>
          </div>
        </div>
      </div>
    )
  }

  if (!product) {
    return (
      <div style={{ minHeight: '100vh', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
        <div style={{ textAlign: 'center' }}>
          <Package size={48} color="var(--text-muted)" style={{ marginBottom: '16px' }} />
          <h2 style={{ marginBottom: '8px' }}>Product not found</h2>
          <button onClick={() => navigate('/')} className="btn btn-primary">Go Home</button>
        </div>
      </div>
    )
  }

  const imageSrc = (!imgError && product.image_url)
    ? product.image_url
    : CATEGORY_IMAGES[product.category_id] || CATEGORY_IMAGES[1]

  return (
    <div style={{ minHeight: '100vh', background: 'var(--bg-secondary)' }}>
      {/* Back nav */}
      <div style={{ background: 'var(--bg-primary)', borderBottom: '1px solid var(--border)' }}>
        <div className="container" style={{ padding: '16px 24px' }}>
          <button
            onClick={() => navigate(-1)}
            style={{
              display: 'flex', alignItems: 'center', gap: '6px',
              background: 'none', border: 'none', cursor: 'pointer',
              fontSize: '14px', fontWeight: 500, color: 'var(--text-muted)',
            }}
          >
            <ArrowLeft size={16} /> Back
          </button>
        </div>
      </div>

      <div className="container" style={{ padding: '32px 24px' }}>

        {/* Product detail grid */}
        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '48px', marginBottom: '56px' }}>

          {/* Left — image */}
          <motion.div
            initial={{ opacity: 0, x: -20 }} animate={{ opacity: 1, x: 0 }}
            style={{
              borderRadius: 'var(--radius-xl)', overflow: 'hidden',
              boxShadow: '0 20px 60px rgba(0,0,0,0.12)',
              background: 'var(--bg-primary)',
              aspectRatio: '1 / 1',
            }}
          >
            <img
              src={imageSrc}
              alt={product.name}
              onError={() => setImgError(true)}
              style={{ width: '100%', height: '100%', objectFit: 'cover', display: 'block' }}
            />
          </motion.div>

          {/* Right — details */}
          <motion.div
            initial={{ opacity: 0, x: 20 }} animate={{ opacity: 1, x: 0 }}
            style={{ display: 'flex', flexDirection: 'column', gap: '20px' }}
          >
            {/* Brand + category */}
            <div style={{ display: 'flex', gap: '8px', flexWrap: 'wrap' }}>
              {product.brand && (
                <span style={{
                  background: 'rgba(139,92,246,0.1)', color: 'var(--color-secondary)',
                  padding: '4px 14px', borderRadius: 'var(--radius-full)',
                  fontSize: '12px', fontWeight: 700,
                }}>
                  {product.brand}
                </span>
              )}
              {product.category_name && (
                <span style={{
                  background: 'rgba(99,102,241,0.08)', color: 'var(--color-primary)',
                  padding: '4px 14px', borderRadius: 'var(--radius-full)',
                  fontSize: '12px', fontWeight: 600,
                }}>
                  {product.category_name}
                </span>
              )}
            </div>

            {/* Name */}
            <h1 style={{ fontSize: '28px', fontWeight: 800, letterSpacing: '-0.03em', lineHeight: 1.2, color: 'var(--text-primary)', margin: 0 }}>
              {product.name}
            </h1>

            {/* Rating display */}
            <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
              <StarRating value={Math.round(product.avg_rating || 0)} readonly size={18} />
              <span style={{ fontSize: '15px', fontWeight: 700, color: 'var(--text-primary)' }}>
                {Number(product.avg_rating || 0).toFixed(1)}
              </span>
              <span style={{ fontSize: '13px', color: 'var(--text-muted)' }}>
                ({product.rating_count || 0} ratings)
              </span>
            </div>

            {/* Price */}
            <div>
              <span className="gradient-text" style={{ fontSize: '36px', fontWeight: 900, letterSpacing: '-0.04em' }}>
                ${Number(product.price).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
              </span>
            </div>

            {/* Description */}
            {product.description && (
              <p style={{ fontSize: '15px', color: 'var(--text-secondary)', lineHeight: 1.7, margin: 0 }}>
                {product.description}
              </p>
            )}

            {/* Tags */}
            {product.tags?.length > 0 && (
              <div style={{ display: 'flex', flexWrap: 'wrap', gap: '6px' }}>
                {product.tags.map(tag => (
                  <span key={tag} style={{
                    display: 'flex', alignItems: 'center', gap: '4px',
                    background: 'var(--bg-tertiary)', color: 'var(--text-muted)',
                    padding: '3px 10px', borderRadius: 'var(--radius-full)',
                    fontSize: '11px', fontWeight: 500,
                  }}>
                    <Tag size={10} />{tag}
                  </span>
                ))}
              </div>
            )}

            {/* Add to cart */}
            <motion.button
              whileHover={{ scale: 1.02 }} whileTap={{ scale: 0.98 }}
              onClick={handleAddToCart}
              style={{
                display: 'flex', alignItems: 'center', justifyContent: 'center', gap: '10px',
                padding: '16px 32px', borderRadius: 'var(--radius-full)',
                background: addedToCart ? 'linear-gradient(135deg, #10B981, #059669)' : 'var(--gradient)',
                color: 'white', fontSize: '16px', fontWeight: 700,
                border: 'none', cursor: 'pointer',
                boxShadow: '0 4px 20px rgba(99,102,241,0.35)',
                transition: 'background 0.3s',
              }}
            >
              {addedToCart ? <Check size={20} /> : <ShoppingCart size={20} />}
              {addedToCart ? 'Added to Cart!' : 'Add to Cart'}
            </motion.button>

            {/* Rate this product */}
            <div style={{
              padding: '20px', borderRadius: 'var(--radius-lg)',
              background: 'var(--bg-primary)', border: '1px solid var(--border)',
            }}>
              <p style={{ fontSize: '13px', fontWeight: 600, color: 'var(--text-secondary)', marginBottom: '12px' }}>
                {rated ? 'Thanks for rating!' : 'Rate this product'}
              </p>
              <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
                {rated
                  ? <StarRating value={userRating} readonly size={22} />
                  : <StarRating value={userRating} onRate={handleRate} size={22} />
                }
                {rated && (
                  <span style={{ fontSize: '13px', color: '#10B981', fontWeight: 600, display: 'flex', alignItems: 'center', gap: '4px' }}>
                    <Check size={14} /> Saved
                  </span>
                )}
              </div>
            </div>
          </motion.div>
        </div>

        {/* Frequently bought together */}
        <div>
          <div style={{ display: 'flex', alignItems: 'center', gap: '10px', marginBottom: '20px' }}>
            <div style={{ width: 6, height: 28, borderRadius: 3, background: 'var(--gradient)' }} />
            <h2 style={{ fontSize: '20px', fontWeight: 800, letterSpacing: '-0.02em', margin: 0 }}>
              Frequently Bought Together
            </h2>
          </div>
          <p style={{ fontSize: '13px', color: 'var(--text-muted)', marginBottom: '24px', marginTop: '-12px' }}>
            Customers who viewed this product also purchased
          </p>

          {abLoading ? (
            <div className="scroll-x">
              {Array.from({ length: 5 }).map((_, i) => (
                <div key={i} style={{ width: 220, flexShrink: 0 }}>
                  <SkeletonCard height={280} />
                </div>
              ))}
            </div>
          ) : alsoBought.length === 0 ? (
            <div style={{
              padding: '40px', border: '1.5px dashed var(--border)',
              borderRadius: 'var(--radius-lg)', textAlign: 'center',
              color: 'var(--text-muted)', fontSize: '14px',
            }}>
              Be the first to purchase! Recommendations will appear as more customers buy together.
            </div>
          ) : (
            <div className="scroll-x" style={{ paddingBottom: '12px' }}>
              {alsoBought.map((item, i) => (
                <RecommendationCard key={item.product.id} item={item} method="also-bought" index={i} />
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
