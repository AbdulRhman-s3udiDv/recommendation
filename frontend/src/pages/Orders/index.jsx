import { useEffect, useState } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import { ChevronDown, ChevronUp, Package, CheckCircle } from 'lucide-react'
import { getOrders } from '../../api/orders'

function OrderRow({ order }) {
  const [open, setOpen] = useState(false)
  const date = new Date(order.created_at).toLocaleDateString('en-US', { year: 'numeric', month: 'short', day: 'numeric' })

  return (
    <div className="card" style={{ overflow: 'hidden' }}>
      <div
        onClick={() => setOpen(o => !o)}
        style={{ padding: '16px 20px', display: 'flex', alignItems: 'center', gap: '16px', cursor: 'pointer' }}
      >
        <div style={{ width: 36, height: 36, borderRadius: '10px', background: 'rgba(16,185,129,0.1)', display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0 }}>
          <CheckCircle size={18} color="#10B981" />
        </div>
        <div style={{ flex: 1 }}>
          <p style={{ fontSize: '14px', fontWeight: 700, marginBottom: '2px' }}>Order #{order.id}</p>
          <p style={{ fontSize: '12px', color: 'var(--text-muted)' }}>{date} · {order.items.length} item{order.items.length !== 1 ? 's' : ''}</p>
        </div>
        <span style={{ fontSize: '16px', fontWeight: 800 }} className="gradient-text">
          ${Number(order.total_amount).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
        </span>
        <span style={{ padding: '3px 10px', borderRadius: 'var(--radius-full)', fontSize: '11px', fontWeight: 700, background: 'rgba(16,185,129,0.1)', color: '#10B981', textTransform: 'uppercase' }}>
          {order.status}
        </span>
        {open ? <ChevronUp size={16} color="var(--text-muted)" /> : <ChevronDown size={16} color="var(--text-muted)" />}
      </div>

      <AnimatePresence>
        {open && (
          <motion.div
            initial={{ height: 0, opacity: 0 }}
            animate={{ height: 'auto', opacity: 1 }}
            exit={{ height: 0, opacity: 0 }}
            transition={{ duration: 0.2 }}
            style={{ overflow: 'hidden' }}
          >
            <div style={{ borderTop: '1px solid var(--border)', padding: '16px 20px', display: 'flex', flexDirection: 'column', gap: '10px' }}>
              {order.items.map(item => (
                <div key={item.id} style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
                  <div style={{ width: 44, height: 44, borderRadius: '10px', overflow: 'hidden', flexShrink: 0 }}>
                    <img
                      src={item.product.image_url || 'https://images.unsplash.com/photo-1498049794561-7780e7231661?auto=format&fit=crop&w=88&q=80'}
                      alt={item.product.name}
                      style={{ width: '100%', height: '100%', objectFit: 'cover' }}
                    />
                  </div>
                  <div style={{ flex: 1, minWidth: 0 }}>
                    <p style={{ fontSize: '13px', fontWeight: 600, color: 'var(--text-primary)', overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}>
                      {item.product.name}
                    </p>
                    <p style={{ fontSize: '12px', color: 'var(--text-muted)' }}>Qty: {item.quantity}</p>
                  </div>
                  <span style={{ fontSize: '14px', fontWeight: 700, flexShrink: 0 }}>
                    ${(item.price_at_purchase * item.quantity).toLocaleString('en-US', { minimumFractionDigits: 0, maximumFractionDigits: 0 })}
                  </span>
                </div>
              ))}
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  )
}

export default function Orders() {
  const [orders, setOrders] = useState([])
  const [isLoading, setIsLoading] = useState(true)

  useEffect(() => {
    getOrders()
      .then(({ data }) => setOrders(data))
      .finally(() => setIsLoading(false))
  }, [])

  return (
    <div style={{ minHeight: '100vh', background: 'var(--bg-secondary)' }}>
      <div style={{ background: 'linear-gradient(135deg, #F8FAFF 0%, #F0EDFF 100%)', borderBottom: '1px solid var(--border)', padding: '32px 0' }}>
        <div className="container">
          <h1 style={{ fontSize: '32px', fontWeight: 900, letterSpacing: '-0.03em' }}>Order History</h1>
          <p style={{ color: 'var(--text-muted)', marginTop: '4px' }}>Each purchase improves your AI recommendations</p>
        </div>
      </div>

      <div className="container" style={{ padding: '32px 24px', maxWidth: '800px' }}>
        {isLoading ? (
          <div style={{ textAlign: 'center', padding: '80px 0', color: 'var(--text-muted)' }}>
            Loading orders…
          </div>
        ) : orders.length === 0 ? (
          <div style={{ textAlign: 'center', padding: '80px 0' }}>
            <div style={{ width: 64, height: 64, borderRadius: '16px', background: 'var(--bg-tertiary)', display: 'flex', alignItems: 'center', justifyContent: 'center', margin: '0 auto 16px' }}>
              <Package size={28} color="var(--text-muted)" />
            </div>
            <p style={{ fontSize: '16px', fontWeight: 600, marginBottom: '8px' }}>No orders yet</p>
            <p style={{ color: 'var(--text-muted)' }}>Add products to your cart and checkout to get started</p>
          </div>
        ) : (
          <div style={{ display: 'flex', flexDirection: 'column', gap: '12px' }}>
            {orders.map((order, i) => (
              <motion.div key={order.id} initial={{ opacity: 0, y: 16 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: i * 0.05 }}>
                <OrderRow order={order} />
              </motion.div>
            ))}
          </div>
        )}
      </div>
    </div>
  )
}
