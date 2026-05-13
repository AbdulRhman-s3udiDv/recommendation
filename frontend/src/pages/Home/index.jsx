import { useEffect, useState, useCallback } from 'react'
import { motion } from 'framer-motion'
import { Search, X, ChevronDown, Sparkles, Smartphone, ShoppingBag, BookOpen, Home as HomeIcon, Dumbbell, Paintbrush, Gamepad2, Car, Grid3X3 } from 'lucide-react'
import { searchProducts } from '../../api/products'
import useProductStore from '../../stores/productStore'
import useRecommendationStore from '../../stores/recommendationStore'
import ProductCard from '../../components/products/ProductCard'
import RecommendationCard from '../../components/products/RecommendationCard'
import SkeletonCard from '../../components/shared/SkeletonCard'

const CATEGORIES = [
  { id: null,  name: 'All',          Icon: Grid3X3 },
  { id: 1,     name: 'Electronics',  Icon: Smartphone },
  { id: 2,     name: 'Clothing',     Icon: ShoppingBag },
  { id: 3,     name: 'Books',        Icon: BookOpen },
  { id: 4,     name: 'Home',         Icon: HomeIcon },
  { id: 5,     name: 'Sports',       Icon: Dumbbell },
  { id: 6,     name: 'Beauty',       Icon: Paintbrush },
  { id: 7,     name: 'Toys',         Icon: Gamepad2 },
  { id: 8,     name: 'Auto',         Icon: Car },
]

export default function Home() {
  const { products, isLoading, total, fetchProducts, setFilters, filters, loadMore } = useProductStore()
  const { byMethod, fetchMethod } = useRecommendationStore()
  const [query, setQuery] = useState('')
  const [searchResults, setSearchResults] = useState(null)
  const [activeCategory, setActiveCategory] = useState(null)
  const [searching, setSearching] = useState(false)

  useEffect(() => {
    fetchProducts()
    fetchMethod('hybrid', 5)
  }, [fetchProducts, fetchMethod])

  const handleSearch = useCallback(async (q) => {
    if (!q.trim()) { setSearchResults(null); return }
    setSearching(true)
    try {
      const { data } = await searchProducts(q)
      setSearchResults(data)
    } finally {
      setSearching(false)
    }
  }, [])

  useEffect(() => {
    const timer = setTimeout(() => handleSearch(query), 350)
    return () => clearTimeout(timer)
  }, [query, handleSearch])

  const handleCategoryFilter = (id) => {
    setActiveCategory(id)
    setSearchResults(null)
    setQuery('')
    if (id === null) {
      setFilters({})
    } else {
      setFilters({ category_id: id })
    }
  }

  const displayProducts = searchResults ?? products
  const hybridRecs = byMethod['hybrid']?.items?.slice(0, 5) || []

  const CATEGORY_IMAGES = {
    1: 'https://images.unsplash.com/photo-1498049794561-7780e7231661?auto=format&fit=crop&w=88&q=80',
    2: 'https://images.unsplash.com/photo-1445205170230-053b83016050?auto=format&fit=crop&w=88&q=80',
    3: 'https://images.unsplash.com/photo-1495446815901-a7297e633e8d?auto=format&fit=crop&w=88&q=80',
    4: 'https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?auto=format&fit=crop&w=88&q=80',
    5: 'https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?auto=format&fit=crop&w=88&q=80',
    6: 'https://images.unsplash.com/photo-1596462502278-27bfdc403348?auto=format&fit=crop&w=88&q=80',
    7: 'https://images.unsplash.com/photo-1558060370-d644479cb6f7?auto=format&fit=crop&w=88&q=80',
    8: 'https://images.unsplash.com/photo-1492144534655-ae79c964c9d7?auto=format&fit=crop&w=88&q=80',
  }

  return (
    <div style={{ minHeight: '100vh' }}>
      {/* Hero */}
      <div style={{ background: 'linear-gradient(135deg, #F8FAFF 0%, #F0EDFF 50%, #FDF2FF 100%)', borderBottom: '1px solid var(--border)', padding: '60px 0 50px' }}>
        <div className="container">
          <motion.div
            initial={{ opacity: 0, y: 30 }} animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.7, ease: [0.22, 1, 0.36, 1] }}
            style={{ textAlign: 'center', maxWidth: '640px', margin: '0 auto' }}
          >
            <motion.div
              initial={{ scale: 0.8, opacity: 0 }} animate={{ scale: 1, opacity: 1 }}
              transition={{ delay: 0.1 }}
              style={{ display: 'inline-flex', alignItems: 'center', gap: '8px', background: 'rgba(99,102,241,0.08)', border: '1px solid rgba(99,102,241,0.2)', borderRadius: 'var(--radius-full)', padding: '6px 16px', marginBottom: '24px', fontSize: '13px', fontWeight: 600, color: 'var(--color-primary)' }}
            >
              <Sparkles size={14} /> 7 AI algorithms working for you
            </motion.div>

            <h1 style={{ fontSize: '52px', fontWeight: 900, lineHeight: 1.08, letterSpacing: '-0.04em', marginBottom: '16px' }}>
              Discover products<br /><span className="gradient-text">you'll love</span>
            </h1>
            <p style={{ fontSize: '17px', color: 'var(--text-muted)', marginBottom: '32px', lineHeight: 1.6 }}>
              Powered by collaborative filtering, content analysis, and neural networks — all learning from your taste.
            </p>

            {/* Search bar */}
            <div style={{ position: 'relative', maxWidth: '480px', margin: '0 auto' }}>
              <Search size={18} style={{ position: 'absolute', left: '16px', top: '50%', transform: 'translateY(-50%)', color: 'var(--text-muted)' }} />
              <input
                type="text" value={query} onChange={e => setQuery(e.target.value)}
                placeholder="Search products, brands, categories…"
                className="input"
                style={{ paddingLeft: '46px', paddingRight: query ? '44px' : '16px', height: '52px', fontSize: '15px', borderRadius: 'var(--radius-full)', boxShadow: '0 4px 20px rgba(99,102,241,0.15)', border: '2px solid transparent' }}
              />
              {query && (
                <button onClick={() => { setQuery(''); setSearchResults(null) }}
                  style={{ position: 'absolute', right: '16px', top: '50%', transform: 'translateY(-50%)', background: 'none', border: 'none', cursor: 'pointer', color: 'var(--text-muted)' }}>
                  <X size={16} />
                </button>
              )}
            </div>
          </motion.div>
        </div>
      </div>

      <div className="container" style={{ padding: '32px 24px' }}>
        <div style={{ display: 'flex', gap: '28px', alignItems: 'flex-start' }}>
          {/* Main content */}
          <div style={{ flex: 1, minWidth: 0 }}>
            {/* Category pills */}
            <div className="scroll-x" style={{ marginBottom: '28px', paddingBottom: '4px' }}>
              {CATEGORIES.map(cat => {
                const isActive = activeCategory === cat.id
                return (
                  <motion.button
                    key={String(cat.id)}
                    whileHover={{ scale: 1.03 }} whileTap={{ scale: 0.97 }}
                    onClick={() => handleCategoryFilter(cat.id)}
                    style={{
                      display: 'flex', alignItems: 'center', gap: '6px',
                      padding: '8px 18px', borderRadius: 'var(--radius-full)',
                      border: `1.5px solid ${isActive ? 'var(--color-primary)' : 'var(--border)'}`,
                      background: isActive ? 'rgba(99,102,241,0.08)' : 'var(--bg-primary)',
                      color: isActive ? 'var(--color-primary)' : 'var(--text-secondary)',
                      fontSize: '13px', fontWeight: 600, cursor: 'pointer', whiteSpace: 'nowrap',
                      transition: 'var(--transition)',
                    }}
                  >
                    <cat.Icon size={14} />{cat.name}
                  </motion.button>
                )
              })}
            </div>

            {!searchResults && (
              <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: '20px' }}>
                <p style={{ fontSize: '14px', color: 'var(--text-muted)' }}>
                  Showing <strong style={{ color: 'var(--text-primary)' }}>{products.length}</strong> of <strong style={{ color: 'var(--text-primary)' }}>{total}</strong> products
                </p>
              </div>
            )}

            {searchResults && (
              <div style={{ marginBottom: '20px' }}>
                <p style={{ fontSize: '14px', color: 'var(--text-muted)' }}>
                  {searching ? 'Searching…' : `Found ${searchResults.length} results for "${query}"`}
                </p>
              </div>
            )}

            {isLoading && products.length === 0 ? (
              <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(220px, 1fr))', gap: '20px' }}>
                {Array.from({ length: 8 }).map((_, i) => <SkeletonCard key={i} height={320} />)}
              </div>
            ) : displayProducts.length === 0 ? (
              <div style={{ textAlign: 'center', padding: '80px 0', color: 'var(--text-muted)' }}>
                <div style={{ width: 64, height: 64, borderRadius: '16px', background: 'var(--bg-tertiary)', display: 'flex', alignItems: 'center', justifyContent: 'center', margin: '0 auto 16px' }}>
                  <Search size={28} color="var(--text-muted)" />
                </div>
                <h3 style={{ fontSize: '18px', fontWeight: 600, marginBottom: '8px', color: 'var(--text-primary)' }}>No products found</h3>
                <p>Try a different search term or category</p>
              </div>
            ) : (
              <>
                <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(220px, 1fr))', gap: '20px' }}>
                  {displayProducts.map((product, i) => (
                    <ProductCard key={product.id} product={product} index={i} />
                  ))}
                </div>
                {!searchResults && products.length < total && (
                  <div style={{ textAlign: 'center', marginTop: '36px' }}>
                    <motion.button
                      whileHover={{ scale: 1.02 }} whileTap={{ scale: 0.98 }}
                      onClick={loadMore} disabled={isLoading}
                      className="btn btn-secondary"
                      style={{ padding: '12px 32px', fontSize: '14px' }}
                    >
                      {isLoading ? 'Loading…' : <><ChevronDown size={16} /> Load more</>}
                    </motion.button>
                  </div>
                )}
              </>
            )}
          </div>

          {/* Sidebar — Hybrid recs */}
          <motion.aside
            initial={{ opacity: 0, x: 20 }} animate={{ opacity: 1, x: 0 }} transition={{ delay: 0.3 }}
            style={{ width: '280px', flexShrink: 0, position: 'sticky', top: '88px', display: 'flex', flexDirection: 'column', gap: '12px' }}
          >
            <div style={{ display: 'flex', alignItems: 'center', gap: '8px', marginBottom: '4px' }}>
              <div style={{ width: 6, height: 24, borderRadius: 3, background: 'var(--gradient)' }} />
              <h3 style={{ fontSize: '15px', fontWeight: 700 }}>Just for you</h3>
            </div>
            <p style={{ fontSize: '12px', color: 'var(--text-muted)', marginBottom: '8px', lineHeight: 1.5 }}>
              Hybrid AI — blending 6 algorithms for your taste
            </p>
            {hybridRecs.length === 0
              ? Array.from({ length: 3 }).map((_, i) => <SkeletonCard key={i} height={100} />)
              : hybridRecs.map((item, i) => (
                <motion.div
                  key={item.product.id}
                  initial={{ opacity: 0, x: 20 }} animate={{ opacity: 1, x: 0 }} transition={{ delay: 0.4 + i * 0.1 }}
                  className="card"
                  style={{ padding: '12px', display: 'flex', gap: '12px', alignItems: 'center' }}
                >
                  <div style={{ width: 44, height: 44, borderRadius: '10px', overflow: 'hidden', flexShrink: 0 }}>
                    <img
                      src={CATEGORY_IMAGES[item.product.category_id] || CATEGORY_IMAGES[1]}
                      alt={item.product.name}
                      style={{ width: '100%', height: '100%', objectFit: 'cover' }}
                    />
                  </div>
                  <div style={{ minWidth: 0 }}>
                    <p style={{ fontSize: '12px', fontWeight: 600, color: 'var(--text-primary)', marginBottom: '2px', overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}>
                      {item.product.name}
                    </p>
                    <p className="gradient-text" style={{ fontSize: '13px', fontWeight: 800 }}>
                      ${Number(item.product.price).toLocaleString()}
                    </p>
                  </div>
                </motion.div>
              ))
            }
          </motion.aside>
        </div>
      </div>
    </div>
  )
}
