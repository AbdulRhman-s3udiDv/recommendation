import { useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { motion, AnimatePresence } from 'framer-motion'
import { ShoppingCart, Trash2, Plus, Minus, ArrowRight, Package, CheckCircle } from 'lucide-react'
import useCartStore from '../../stores/cartStore'
import ProductCard from '../../components/products/ProductCard'

export default function Cart() {
  const navigate = useNavigate()
  const { items, total, itemCount, alsoBought, isLoading, fetchCart, updateItem, removeItem, checkout, checkoutDone } = useCartStore()

  useEffect(() => { fetchCart() }, [fetchCart])

  const handleCheckout = async () => {
    try {
      await checkout()
    } catch {}
  }

  if (checkoutDone) {
    return (
      <div style={{ minHeight: '80vh', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
        <motion.div initial={{ scale: 0.8, opacity: 0 }} animate={{ scale: 1, opacity: 1 }} style={{ textAlign: 'center', maxWidth: 400 }}>
          <div style={{ width: 80, height: 80, borderRadius: '50%', background: 'var(--gradient)', display: 'flex', alignItems: 'center', justifyContent: 'center', margin: '0 auto 24px' }}>
            <CheckCircle size={40} color="white" />
          </div>
          <h2 style={{ fontSize: '26px', fontWeight: 800, marginBottom: '12px' }}>Order placed!</h2>
          <p style={{ color: 'var(--text-muted)', marginBottom: '28px', lineHeight: 1.6 }}>
            Your purchase history has been recorded. Our AI will use it to improve your recommendations.
          </p>
          <div style={{ display: 'flex', gap: '12px', justifyContent: 'center' }}>
            <button onClick={() => navigate('/orders')} className="btn btn-secondary" style={{ padding: '11px 22px' }}>
              View orders
            </button>
            <button onClick={() => navigate('/')} className="btn btn-primary" style={{ padding: '11px 22px' }}>
              Keep shopping <ArrowRight size={16} />
            </button>
          </div>
        </motion.div>
      </div>
    )
  }

  if (isLoading) {
    return (
      <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', minHeight: '60vh' }}>
        <p style={{ color: 'var(--text-muted)' }}>Loading cart…</p>
      </div>
    )
  }

  return (
    <div style={{ minHeight: '100vh', background: 'var(--bg-secondary)' }}>
      {/* Header */}
      <div style={{ background: 'linear-gradient(135deg, #F8FAFF 0%, #F0EDFF 100%)', borderBottom: '1px solid var(--border)', padding: '32px 0' }}>
        <div className="container">
          <h1 style={{ fontSize: '32px', fontWeight: 900, letterSpacing: '-0.03em' }}>
            Shopping Cart
            {itemCount > 0 && (
              <span style={{ marginLeft: '12px', fontSize: '16px', fontWeight: 600, color: 'var(--color-primary)' }}>
                {itemCount} item{itemCount !== 1 ? 's' : ''}
              </span>
            )}
          </h1>
        </div>
      </div>

      <div className="container" style={{ padding: '32px 24px' }}>
        {items.length === 0 ? (
          <motion.div
            initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }}
            style={{ textAlign: 'center', padding: '80px 0' }}
          >
            <div style={{ width: 80, height: 80, borderRadius: '20px', background: 'var(--bg-tertiary)', display: 'flex', alignItems: 'center', justifyContent: 'center', margin: '0 auto 20px' }}>
              <ShoppingCart size={36} color="var(--text-muted)" />
            </div>
            <h3 style={{ fontSize: '20px', fontWeight: 700, marginBottom: '8px' }}>Your cart is empty</h3>
            <p style={{ color: 'var(--text-muted)', marginBottom: '24px' }}>Browse products and add them to your cart</p>
            <button onClick={() => navigate('/')} className="btn btn-primary" style={{ padding: '12px 28px' }}>
              Start shopping <ArrowRight size={16} />
            </button>
          </motion.div>
        ) : (
          <div style={{ display: 'grid', gridTemplateColumns: '1fr 320px', gap: '28px', alignItems: 'flex-start' }}>
            {/* Cart items */}
            <div style={{ display: 'flex', flexDirection: 'column', gap: '12px' }}>
              <AnimatePresence>
                {items.map(item => (
                  <motion.div
                    key={item.product_id}
                    initial={{ opacity: 0, x: -20 }}
                    animate={{ opacity: 1, x: 0 }}
                    exit={{ opacity: 0, x: -20 }}
                    className="card"
                    style={{ padding: '16px', display: 'flex', gap: '16px', alignItems: 'center' }}
                  >
                    {/* Product image */}
                    <div style={{ width: 80, height: 80, borderRadius: '12px', overflow: 'hidden', flexShrink: 0 }}>
                      <img
                        src={item.product.image_url || `https://images.unsplash.com/photo-1498049794561-7780e7231661?auto=format&fit=crop&w=160&q=80`}
                        alt={item.product.name}
                        style={{ width: '100%', height: '100%', objectFit: 'cover' }}
                      />
                    </div>

                    {/* Info */}
                    <div style={{ flex: 1, minWidth: 0 }}>
                      <p style={{ fontSize: '14px', fontWeight: 600, marginBottom: '4px', color: 'var(--text-primary)' }}>
                        {item.product.name}
                      </p>
                      {item.product.brand && (
                        <p style={{ fontSize: '12px', color: 'var(--text-muted)', marginBottom: '4px' }}>{item.product.brand}</p>
                      )}
                      <span className="gradient-text" style={{ fontSize: '16px', fontWeight: 800 }}>
                        ${Number(item.product.price).toLocaleString()}
                      </span>
                    </div>

                    {/* Quantity stepper */}
                    <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                      <button
                        onClick={() => updateItem(item.product_id, item.quantity - 1)}
                        style={{ width: 28, height: 28, borderRadius: '8px', border: '1px solid var(--border)', background: 'var(--bg-secondary)', cursor: 'pointer', display: 'flex', alignItems: 'center', justifyContent: 'center' }}
                      >
                        <Minus size={12} />
                      </button>
                      <span style={{ fontSize: '14px', fontWeight: 700, minWidth: '20px', textAlign: 'center' }}>{item.quantity}</span>
                      <button
                        onClick={() => updateItem(item.product_id, item.quantity + 1)}
                        style={{ width: 28, height: 28, borderRadius: '8px', border: '1px solid var(--border)', background: 'var(--bg-secondary)', cursor: 'pointer', display: 'flex', alignItems: 'center', justifyContent: 'center' }}
                      >
                        <Plus size={12} />
                      </button>
                    </div>

                    {/* Subtotal */}
                    <div style={{ minWidth: '80px', textAlign: 'right' }}>
                      <p style={{ fontSize: '15px', fontWeight: 700 }}>
                        ${(Number(item.product.price) * item.quantity).toLocaleString('en-US', { minimumFractionDigits: 0, maximumFractionDigits: 0 })}
                      </p>
                    </div>

                    {/* Remove */}
                    <button
                      onClick={() => removeItem(item.product_id)}
                      style={{ padding: '6px', background: 'none', border: 'none', cursor: 'pointer', color: 'var(--text-muted)', borderRadius: '8px' }}
                    >
                      <Trash2 size={16} />
                    </button>
                  </motion.div>
                ))}
              </AnimatePresence>
            </div>

            {/* Order summary */}
            <div style={{ position: 'sticky', top: '88px' }}>
              <div className="card" style={{ padding: '24px' }}>
                <h3 style={{ fontSize: '16px', fontWeight: 700, marginBottom: '20px' }}>Order Summary</h3>

                <div style={{ display: 'flex', flexDirection: 'column', gap: '12px', marginBottom: '20px' }}>
                  {items.map(item => (
                    <div key={item.product_id} style={{ display: 'flex', justifyContent: 'space-between', fontSize: '13px' }}>
                      <span style={{ color: 'var(--text-muted)', flex: 1, marginRight: '8px', overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}>
                        {item.product.name} × {item.quantity}
                      </span>
                      <span style={{ fontWeight: 600, flexShrink: 0 }}>
                        ${(Number(item.product.price) * item.quantity).toLocaleString('en-US', { minimumFractionDigits: 0, maximumFractionDigits: 0 })}
                      </span>
                    </div>
                  ))}
                </div>

                <div style={{ borderTop: '1px solid var(--border)', paddingTop: '16px', display: 'flex', justifyContent: 'space-between', marginBottom: '20px' }}>
                  <span style={{ fontSize: '15px', fontWeight: 700 }}>Total</span>
                  <span className="gradient-text" style={{ fontSize: '22px', fontWeight: 900 }}>
                    ${total.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
                  </span>
                </div>

                <div style={{ padding: '10px 12px', background: 'rgba(99,102,241,0.06)', borderRadius: 'var(--radius-md)', marginBottom: '16px', fontSize: '12px', color: 'var(--text-muted)', lineHeight: 1.5 }}>
                  <Package size={12} style={{ display: 'inline', marginRight: '4px' }} />
                  Purchase history feeds your AI recommendations — improving them for future sessions.
                </div>

                <motion.button
                  whileHover={{ scale: 1.01 }} whileTap={{ scale: 0.99 }}
                  onClick={handleCheckout}
                  className="btn btn-primary"
                  style={{ width: '100%', padding: '14px', fontSize: '15px' }}
                >
                  Place Order <ArrowRight size={16} />
                </motion.button>
              </div>
            </div>
          </div>
        )}

        {/* Also bought section */}
        {alsoBought.length > 0 && (
          <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} style={{ marginTop: '48px' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '10px', marginBottom: '20px' }}>
              <div style={{ width: 4, height: 24, borderRadius: 2, background: 'var(--gradient)' }} />
              <h2 style={{ fontSize: '18px', fontWeight: 700 }}>Frequently bought together</h2>
            </div>
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(220px, 1fr))', gap: '16px' }}>
              {alsoBought.map((item, i) => (
                <ProductCard key={item.product.id} product={item.product} index={i} />
              ))}
            </div>
          </motion.div>
        )}
      </div>
    </div>
  )
}
