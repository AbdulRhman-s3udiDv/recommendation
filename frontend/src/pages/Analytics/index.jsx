import { useEffect, useState } from 'react'
import { motion } from 'framer-motion'
import {
  RadarChart, Radar, PolarGrid, PolarAngleAxis, ResponsiveContainer,
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend,
  PieChart, Pie, Cell, Sector,
} from 'recharts'
import { getComparison, getUserActivity } from '../../api/analytics'
import { TrendingUp, Award, BarChart3, Target } from 'lucide-react'

const METHOD_COLORS = {
  'user-based': '#3B82F6', user_based: '#3B82F6',
  'item-based': '#06B6D4', item_based: '#06B6D4',
  svd:          '#10B981',
  ncf:          '#8B5CF6',
  tfidf:        '#F59E0B',
  knowledge:    '#EC4899',
}

const METHOD_LABELS = {
  'user-based': 'User-CF', user_based: 'User-CF',
  'item-based': 'Item-CF', item_based: 'Item-CF',
  svd:          'SVD',
  ncf:          'NCF',
  tfidf:        'TF-IDF',
  knowledge:    'Knowledge',
}

const METRICS = [
  { key: 'precision_at_5', label: 'Precision@5', unit: '', format: v => (v * 100).toFixed(1) + '%' },
  { key: 'recall_at_5',    label: 'Recall@5',    unit: '', format: v => (v * 100).toFixed(1) + '%' },
  { key: 'f1_at_5',        label: 'F1@5',        unit: '', format: v => (v * 100).toFixed(1) + '%' },
  { key: 'rmse',           label: 'RMSE',         unit: '', format: v => v?.toFixed(3) },
]

const CATEGORY_COLORS = ['#6366F1','#EC4899','#06B6D4','#10B981','#F59E0B','#8B5CF6','#EF4444','#3B82F6']

function MetricCard({ label, value, icon, color, delay, format }) {
  return (
    <motion.div
      initial={{ opacity: 0, scale: 0.95 }}
      animate={{ opacity: 1, scale: 1 }}
      transition={{ delay }}
      className="card"
      style={{ padding: '20px', display: 'flex', alignItems: 'center', gap: '14px' }}
    >
      <div style={{ width: 44, height: 44, borderRadius: '12px', background: `${color}18`, color, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
        {icon}
      </div>
      <div>
        <p style={{ fontSize: '22px', fontWeight: 800, letterSpacing: '-0.02em', color: 'var(--text-primary)' }}>{value}</p>
        <p style={{ fontSize: '12px', color: 'var(--text-muted)', fontWeight: 500 }}>{label}</p>
      </div>
    </motion.div>
  )
}

const CustomTooltip = ({ active, payload, label }) => {
  if (!active || !payload?.length) return null
  return (
    <div className="card" style={{ padding: '12px 16px', border: '1px solid var(--border)', minWidth: 160 }}>
      <p style={{ fontSize: '12px', fontWeight: 700, color: 'var(--text-primary)', marginBottom: '8px' }}>{label}</p>
      {payload.map(p => (
        <div key={p.name} style={{ display: 'flex', alignItems: 'center', gap: '8px', marginBottom: '4px' }}>
          <div style={{ width: 8, height: 8, borderRadius: '50%', background: p.color }} />
          <span style={{ fontSize: '12px', color: 'var(--text-muted)' }}>{p.name}:</span>
          <span style={{ fontSize: '12px', fontWeight: 600, color: 'var(--text-primary)' }}>{typeof p.value === 'number' ? p.value.toFixed(3) : p.value}</span>
        </div>
      ))}
    </div>
  )
}

export default function Analytics() {
  const [comparison, setComparison] = useState([])
  const [activity, setActivity] = useState(null)
  const [activeMetric, setActiveMetric] = useState('f1_at_5')
  const [sortCol, setSortCol] = useState('f1_at_5')
  const [sortDir, setSortDir] = useState('desc')
  const [isLoading, setIsLoading] = useState(true)

  useEffect(() => {
    Promise.all([getComparison(), getUserActivity()])
      .then(([c, a]) => {
        setComparison(c.data || [])
        setActivity(a.data || null)
      })
      .catch(() => {})
      .finally(() => setIsLoading(false))
  }, [])

  const radarData = comparison.map(row => ({
    method: METHOD_LABELS[row.method] || row.method,
    'Precision@5': row.precision_at_5 ? +(row.precision_at_5 * 100).toFixed(1) : 0,
    'Recall@5': row.recall_at_5 ? +(row.recall_at_5 * 100).toFixed(1) : 0,
    'F1@5': row.f1_at_5 ? +(row.f1_at_5 * 100).toFixed(1) : 0,
  }))

  const barData = comparison.map(row => ({
    name: METHOD_LABELS[row.method] || row.method,
    value: row[activeMetric] ? (activeMetric === 'rmse' ? +row[activeMetric].toFixed(3) : +(row[activeMetric] * 100).toFixed(1)) : 0,
    color: METHOD_COLORS[row.method] || '#6366F1',
  }))

  const categoryData = activity?.category_breakdown
    ? Object.entries(activity.category_breakdown).map(([name, count], i) => ({ name, value: count, color: CATEGORY_COLORS[i % CATEGORY_COLORS.length] }))
    : []

  const sorted = [...comparison].sort((a, b) => sortDir === 'desc' ? (b[sortCol] || 0) - (a[sortCol] || 0) : (a[sortCol] || 0) - (b[sortCol] || 0))
  const best = sorted[0]

  const handleSort = col => {
    if (sortCol === col) setSortDir(d => d === 'desc' ? 'asc' : 'desc')
    else { setSortCol(col); setSortDir('desc') }
  }

  const ColHeader = ({ col, children }) => (
    <th onClick={() => handleSort(col)} style={{ padding: '12px 16px', textAlign: 'left', fontSize: '12px', fontWeight: 700, color: sortCol === col ? 'var(--color-primary)' : 'var(--text-muted)', cursor: 'pointer', userSelect: 'none', background: 'var(--bg-secondary)', borderBottom: '1px solid var(--border)', whiteSpace: 'nowrap' }}>
      {children} {sortCol === col ? (sortDir === 'desc' ? '↓' : '↑') : ''}
    </th>
  )

  return (
    <div style={{ minHeight: '100vh', background: 'var(--bg-secondary)' }}>
      <div style={{ background: 'linear-gradient(135deg, #F8FAFF 0%, #F0EDFF 100%)', borderBottom: '1px solid var(--border)', padding: '40px 0 32px' }}>
        <div className="container">
          <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }}>
            <p style={{ fontSize: '13px', color: 'var(--color-primary)', fontWeight: 600, marginBottom: '6px' }}>PERFORMANCE INSIGHTS</p>
            <h1 style={{ fontSize: '36px', fontWeight: 900, letterSpacing: '-0.03em', marginBottom: '6px' }}>Algorithm Dashboard</h1>
            <p style={{ color: 'var(--text-muted)', fontSize: '15px' }}>Compare how each recommendation method performs on your data</p>
          </motion.div>
        </div>
      </div>

      <div className="container" style={{ padding: '32px 24px' }}>
        {isLoading ? (
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', height: '300px', color: 'var(--text-muted)' }}>
            <div style={{ textAlign: 'center' }}>
              <div className="pulse-soft" style={{ marginBottom: '12px', display: 'flex', justifyContent: 'center' }}>
                <BarChart3 size={40} color="var(--color-primary)" />
              </div>
              <p>Computing evaluation metrics…</p>
            </div>
          </div>
        ) : (
          <>
            {/* Top stats */}
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: '14px', marginBottom: '32px' }}>
              {best && [
                { label: 'Best Algorithm', value: METHOD_LABELS[best.method] || best.method, icon: <Award size={20} />, color: '#F59E0B', format: v => v },
                { label: 'Top F1@5', value: best.f1_at_5, icon: <Target size={20} />, color: '#10B981', format: v => (v * 100).toFixed(1) + '%' },
                { label: 'Top Precision', value: best.precision_at_5, icon: <TrendingUp size={20} />, color: '#6366F1', format: v => (v * 100).toFixed(1) + '%' },
                { label: 'Algorithms', value: comparison.length, icon: <BarChart3 size={20} />, color: '#8B5CF6', format: v => v },
              ].map((s, i) => (
                <MetricCard key={s.label} {...s} value={s.format(s.value)} delay={i * 0.08} />
              ))}
            </div>

            {/* Charts row */}
            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '20px', marginBottom: '28px' }}>
              {/* Radar */}
              <motion.div initial={{ opacity: 0, x: -20 }} animate={{ opacity: 1, x: 0 }} transition={{ delay: 0.2 }} className="card" style={{ padding: '24px' }}>
                <h3 style={{ fontSize: '15px', fontWeight: 700, marginBottom: '4px' }}>Multi-Metric Radar</h3>
                <p style={{ fontSize: '12px', color: 'var(--text-muted)', marginBottom: '20px' }}>All algorithms vs Precision, Recall, F1</p>
                <ResponsiveContainer width="100%" height={300}>
                  <RadarChart data={radarData}>
                    <PolarGrid stroke="var(--border)" />
                    <PolarAngleAxis dataKey="method" tick={{ fontSize: 11, fill: 'var(--text-muted)', fontWeight: 600 }} />
                    <Radar name="F1@5" dataKey="F1@5" stroke="#6366F1" fill="#6366F1" fillOpacity={0.15} strokeWidth={2} />
                    <Radar name="Precision@5" dataKey="Precision@5" stroke="#8B5CF6" fill="#8B5CF6" fillOpacity={0.1} strokeWidth={2} />
                    <Radar name="Recall@5" dataKey="Recall@5" stroke="#EC4899" fill="#EC4899" fillOpacity={0.1} strokeWidth={2} />
                    <Legend wrapperStyle={{ fontSize: '12px' }} />
                  </RadarChart>
                </ResponsiveContainer>
              </motion.div>

              {/* Bar */}
              <motion.div initial={{ opacity: 0, x: 20 }} animate={{ opacity: 1, x: 0 }} transition={{ delay: 0.25 }} className="card" style={{ padding: '24px' }}>
                <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: '16px' }}>
                  <div>
                    <h3 style={{ fontSize: '15px', fontWeight: 700, marginBottom: '4px' }}>Side-by-Side Comparison</h3>
                    <p style={{ fontSize: '12px', color: 'var(--text-muted)' }}>Sorted by selected metric</p>
                  </div>
                  <div style={{ display: 'flex', gap: '6px', flexWrap: 'wrap' }}>
                    {METRICS.map(m => (
                      <button key={m.key} onClick={() => setActiveMetric(m.key)}
                        style={{
                          padding: '4px 10px', borderRadius: 'var(--radius-full)', fontSize: '11px', fontWeight: 600,
                          background: activeMetric === m.key ? 'var(--gradient)' : 'var(--bg-tertiary)',
                          color: activeMetric === m.key ? 'white' : 'var(--text-muted)',
                          border: 'none', cursor: 'pointer',
                        }}>
                        {m.label}
                      </button>
                    ))}
                  </div>
                </div>
                <ResponsiveContainer width="100%" height={260}>
                  <BarChart data={barData} margin={{ top: 0, right: 0, left: -10, bottom: 0 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="var(--border)" />
                    <XAxis dataKey="name" tick={{ fontSize: 11, fill: 'var(--text-muted)' }} />
                    <YAxis tick={{ fontSize: 11, fill: 'var(--text-muted)' }} />
                    <Tooltip content={<CustomTooltip />} />
                    <Bar dataKey="value" radius={[6, 6, 0, 0]}>
                      {barData.map((entry, i) => (
                        <Cell key={i} fill={entry.color} />
                      ))}
                    </Bar>
                  </BarChart>
                </ResponsiveContainer>
              </motion.div>
            </div>

            {/* Bottom row */}
            <div style={{ display: 'grid', gridTemplateColumns: '2fr 1fr', gap: '20px' }}>
              {/* Table */}
              <motion.div initial={{ opacity: 0, y: 20 }} whileInView={{ opacity: 1, y: 0 }} viewport={{ once: true }} transition={{ delay: 0.1 }} className="card" style={{ overflow: 'hidden' }}>
                <div style={{ padding: '20px 24px', borderBottom: '1px solid var(--border)' }}>
                  <h3 style={{ fontSize: '15px', fontWeight: 700 }}>Full Comparison Table</h3>
                  <p style={{ fontSize: '12px', color: 'var(--text-muted)', marginTop: '2px' }}>Click headers to sort</p>
                </div>
                <div style={{ overflowX: 'auto' }}>
                  <table style={{ width: '100%', borderCollapse: 'collapse' }}>
                    <thead>
                      <tr>
                        <ColHeader col="method">Algorithm</ColHeader>
                        <ColHeader col="rmse">RMSE ↓</ColHeader>
                        <ColHeader col="precision_at_5">Precision@5 ↑</ColHeader>
                        <ColHeader col="recall_at_5">Recall@5 ↑</ColHeader>
                        <ColHeader col="f1_at_5">F1@5 ↑</ColHeader>
                      </tr>
                    </thead>
                    <tbody>
                      {sorted.map((row, i) => {
                        const isBest = row.method === best?.method
                        return (
                          <tr key={row.method} style={{ background: isBest ? 'rgba(99,102,241,0.04)' : i % 2 === 0 ? 'var(--bg-primary)' : 'var(--bg-secondary)' }}>
                            <td style={{ padding: '12px 16px', fontSize: '13px', fontWeight: 600 }}>
                              <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                                <div style={{ width: 8, height: 8, borderRadius: '50%', background: METHOD_COLORS[row.method] || '#6366F1', flexShrink: 0 }} />
                                {METHOD_LABELS[row.method] || row.method}
                                {isBest && <span style={{ fontSize: '10px', padding: '1px 7px', borderRadius: 'var(--radius-full)', background: 'rgba(99,102,241,0.12)', color: 'var(--color-primary)', fontWeight: 700 }}>BEST</span>}
                              </div>
                            </td>
                            {['rmse','precision_at_5','recall_at_5','f1_at_5'].map(col => (
                              <td key={col} style={{ padding: '12px 16px', fontSize: '13px', fontWeight: sortCol === col ? 700 : 400, color: sortCol === col ? 'var(--color-primary)' : 'var(--text-secondary)' }}>
                                {row[col] != null
                                  ? (col === 'rmse' ? row[col].toFixed(3) : (row[col] * 100).toFixed(1) + '%')
                                  : '—'
                                }
                              </td>
                            ))}
                          </tr>
                        )
                      })}
                    </tbody>
                  </table>
                </div>
              </motion.div>

              {/* Pie — user activity */}
              <motion.div initial={{ opacity: 0, y: 20 }} whileInView={{ opacity: 1, y: 0 }} viewport={{ once: true }} transition={{ delay: 0.15 }} className="card" style={{ padding: '24px' }}>
                <h3 style={{ fontSize: '15px', fontWeight: 700, marginBottom: '4px' }}>Your Rating Distribution</h3>
                <p style={{ fontSize: '12px', color: 'var(--text-muted)', marginBottom: '16px' }}>Categories you've interacted with</p>
                {categoryData.length > 0 ? (
                  <>
                    <ResponsiveContainer width="100%" height={180}>
                      <PieChart>
                        <Pie data={categoryData} cx="50%" cy="50%" innerRadius={50} outerRadius={80} paddingAngle={3} dataKey="value">
                          {categoryData.map((entry, i) => (
                            <Cell key={i} fill={entry.color} />
                          ))}
                        </Pie>
                        <Tooltip formatter={(v, n) => [v, n]} />
                      </PieChart>
                    </ResponsiveContainer>
                    <div style={{ display: 'flex', flexDirection: 'column', gap: '6px', marginTop: '8px' }}>
                      {categoryData.slice(0, 5).map(cat => (
                        <div key={cat.name} style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
                          <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                            <div style={{ width: 8, height: 8, borderRadius: '50%', background: cat.color }} />
                            <span style={{ fontSize: '12px', color: 'var(--text-secondary)' }}>{cat.name}</span>
                          </div>
                          <span style={{ fontSize: '12px', fontWeight: 600, color: 'var(--text-primary)' }}>{cat.value}</span>
                        </div>
                      ))}
                    </div>
                  </>
                ) : (
                  <div style={{ height: '200px', display: 'flex', alignItems: 'center', justifyContent: 'center', color: 'var(--text-muted)', fontSize: '13px', textAlign: 'center' }}>
                    Rate some products to see<br />your distribution
                  </div>
                )}
              </motion.div>
            </div>
          </>
        )}
      </div>
    </div>
  )
}
