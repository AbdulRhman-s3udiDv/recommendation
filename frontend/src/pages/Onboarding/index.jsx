import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { motion, AnimatePresence } from 'framer-motion'
import { ArrowRight, ArrowLeft, Check, Sparkles, Smartphone, ShoppingBag, BookOpen, Home, Dumbbell, Paintbrush, Gamepad2, Car } from 'lucide-react'
import { submitPreferences, getOnboardingRecs } from '../../api/onboarding'
import useAuthStore from '../../stores/authStore'
import ProductCard from '../../components/products/ProductCard'

const CATEGORIES = [
  { id: 1, name: 'Electronics', icon: Smartphone },
  { id: 2, name: 'Clothing', icon: ShoppingBag },
  { id: 3, name: 'Books', icon: BookOpen },
  { id: 4, name: 'Home & Kitchen', icon: Home },
  { id: 5, name: 'Sports', icon: Dumbbell },
  { id: 6, name: 'Beauty', icon: Paintbrush },
  { id: 7, name: 'Toys', icon: Gamepad2 },
  { id: 8, name: 'Automotive', icon: Car },
]

const BRANDS = [
  { name: 'Apple', color: '#1d1d1f' },
  { name: 'Samsung', color: '#1428A0' },
  { name: 'Sony', color: '#000' },
  { name: 'Nike', color: '#FF6B00' },
  { name: 'Adidas', color: '#000' },
  { name: 'LG', color: '#A50034' },
  { name: 'Bosch', color: '#0075BF' },
  { name: 'Philips', color: '#0066A2' },
  { name: 'Canon', color: '#CC0000' },
  { name: 'Dell', color: '#007DB8' },
  { name: 'HP', color: '#0096D6' },
  { name: 'Lenovo', color: '#E2231A' },
]

const STEPS = ['Budget', 'Categories', 'Brands', 'Your Picks']

const slideVariants = {
  enter: dir => ({ x: dir > 0 ? 60 : -60, opacity: 0 }),
  center: { x: 0, opacity: 1 },
  exit: dir => ({ x: dir > 0 ? -60 : 60, opacity: 0 }),
}

export default function Onboarding() {
  const navigate = useNavigate()
  const { updateUser } = useAuthStore()
  const [step, setStep] = useState(0)
  const [dir, setDir] = useState(1)
  const [budgetMin, setBudgetMin] = useState(0)
  const [budgetMax, setBudgetMax] = useState(2000)
  const [selectedCategories, setSelectedCategories] = useState([])
  const [selectedBrands, setSelectedBrands] = useState([])
  const [recs, setRecs] = useState([])
  const [isSubmitting, setIsSubmitting] = useState(false)
  const [llmText, setLlmText] = useState('')

  const goNext = () => { setDir(1); setStep(s => s + 1) }
  const goBack = () => { setDir(-1); setStep(s => s - 1) }

  const toggleCategory = id => setSelectedCategories(prev =>
    prev.includes(id) ? prev.filter(c => c !== id) : [...prev, id]
  )

  const toggleBrand = name => setSelectedBrands(prev =>
    prev.includes(name) ? prev.filter(b => b !== name) : [...prev, name]
  )

  const handleFinish = async () => {
    setIsSubmitting(true)
    try {
      await submitPreferences({
        budget_min: budgetMin,
        budget_max: budgetMax,
        category_ids: selectedCategories,
        brand_names: selectedBrands,
      })
      const { data } = await getOnboardingRecs()
      setRecs(data.items || [])
      updateUser({ onboarding_complete: true })

      const es = new EventSource('/api/v1/onboarding/summary')
      es.onmessage = e => {
        if (e.data === '[DONE]') { es.close(); return }
        setLlmText(prev => prev + e.data)
      }
      es.onerror = () => es.close()

      goNext()
    } finally {
      setIsSubmitting(false)
    }
  }

  return (
    <div style={{ minHeight: '100vh', background: 'var(--bg-secondary)', display: 'flex', flexDirection: 'column', alignItems: 'center', padding: '40px 24px' }}>
      {/* Header */}
      <motion.div initial={{ opacity: 0, y: -20 }} animate={{ opacity: 1, y: 0 }} style={{ textAlign: 'center', marginBottom: '40px' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '10px', justifyContent: 'center', marginBottom: '8px' }}>
          <div style={{ width: 36, height: 36, borderRadius: '10px', background: 'var(--gradient)', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
            <Sparkles size={18} color="white" />
          </div>
          <span style={{ fontSize: '20px', fontWeight: 800 }}><span className="gradient-text">Reco</span>AI</span>
        </div>
        <h1 style={{ fontSize: '28px', fontWeight: 800, marginBottom: '8px', letterSpacing: '-0.02em' }}>Personalize your experience</h1>
        <p style={{ color: 'var(--text-muted)' }}>3 quick steps to unlock AI-powered recommendations</p>
      </motion.div>

      {/* Progress bar */}
      <div style={{ width: '100%', maxWidth: '600px', marginBottom: '32px' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '10px' }}>
          {STEPS.map((s, i) => (
            <div key={s} style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: '4px' }}>
              <motion.div
                animate={{
                  background: i < step ? 'var(--gradient)' : i === step ? 'var(--color-primary)' : 'var(--border)',
                  scale: i === step ? 1.1 : 1,
                }}
                style={{
                  width: 28, height: 28,
                  borderRadius: '50%',
                  display: 'flex', alignItems: 'center', justifyContent: 'center',
                  color: i <= step ? 'white' : 'var(--text-muted)',
                  fontSize: '12px', fontWeight: 700,
                }}
              >
                {i < step ? <Check size={14} /> : i + 1}
              </motion.div>
              <span style={{ fontSize: '11px', fontWeight: 500, color: i === step ? 'var(--color-primary)' : 'var(--text-muted)' }}>{s}</span>
            </div>
          ))}
        </div>
        <div style={{ height: 4, background: 'var(--border)', borderRadius: 4, overflow: 'hidden' }}>
          <motion.div animate={{ width: `${(step / (STEPS.length - 1)) * 100}%` }} style={{ height: '100%', background: 'var(--gradient)', borderRadius: 4 }} transition={{ duration: 0.4 }} />
        </div>
      </div>

      {/* Step content */}
      <div style={{ width: '100%', maxWidth: '600px', overflow: 'hidden' }}>
        <AnimatePresence mode="wait" custom={dir}>
          {/* Step 0 — Budget */}
          {step === 0 && (
            <motion.div key="budget" custom={dir} variants={slideVariants} initial="enter" animate="center" exit="exit" transition={{ duration: 0.35, ease: [0.22, 1, 0.36, 1] }}>
              <div className="card" style={{ padding: '36px' }}>
                <h2 style={{ fontSize: '20px', fontWeight: 700, marginBottom: '8px' }}>What's your budget range?</h2>
                <p style={{ color: 'var(--text-muted)', marginBottom: '32px' }}>We'll prioritize products that fit your wallet.</p>

                <div style={{ background: 'var(--gradient)', borderRadius: 'var(--radius-lg)', padding: '20px', textAlign: 'center', marginBottom: '28px' }}>
                  <p style={{ color: 'rgba(255,255,255,0.8)', fontSize: '13px', marginBottom: '4px' }}>Selected range</p>
                  <p style={{ color: 'white', fontSize: '28px', fontWeight: 800, letterSpacing: '-0.02em' }}>
                    ${budgetMin.toLocaleString()} — ${budgetMax.toLocaleString()}
                  </p>
                </div>

                <div style={{ display: 'flex', flexDirection: 'column', gap: '20px' }}>
                  {[
                    { label: 'Minimum', value: budgetMin, setter: setBudgetMin, max: budgetMax - 50 },
                    { label: 'Maximum', value: budgetMax, setter: setBudgetMax, min: budgetMin + 50 },
                  ].map(({ label, value, setter, max, min = 0 }) => (
                    <div key={label}>
                      <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '8px' }}>
                        <span style={{ fontSize: '13px', fontWeight: 600, color: 'var(--text-muted)' }}>{label}</span>
                        <span style={{ fontSize: '13px', fontWeight: 700, color: 'var(--color-primary)' }}>${value.toLocaleString()}</span>
                      </div>
                      <input type="range" min={min} max={max || 5000} value={value}
                        onChange={e => setter(Number(e.target.value))}
                        style={{ width: '100%', accentColor: 'var(--color-primary)' }}
                      />
                    </div>
                  ))}
                </div>

                <button onClick={goNext} className="btn btn-primary" style={{ width: '100%', marginTop: '28px', padding: '13px' }}>
                  Next <ArrowRight size={16} />
                </button>
              </div>
            </motion.div>
          )}

          {/* Step 1 — Categories */}
          {step === 1 && (
            <motion.div key="cats" custom={dir} variants={slideVariants} initial="enter" animate="center" exit="exit" transition={{ duration: 0.35, ease: [0.22, 1, 0.36, 1] }}>
              <div className="card" style={{ padding: '36px' }}>
                <h2 style={{ fontSize: '20px', fontWeight: 700, marginBottom: '8px' }}>Favorite categories</h2>
                <p style={{ color: 'var(--text-muted)', marginBottom: '24px' }}>Pick as many as you like.</p>

                <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: '12px', marginBottom: '28px' }}>
                  {CATEGORIES.map(cat => {
                    const selected = selectedCategories.includes(cat.id)
                    return (
                      <motion.button
                        key={cat.id}
                        whileHover={{ scale: 1.04 }}
                        whileTap={{ scale: 0.96 }}
                        onClick={() => toggleCategory(cat.id)}
                        style={{
                          padding: '16px 8px',
                          borderRadius: 'var(--radius-md)',
                          border: `2px solid ${selected ? 'var(--color-primary)' : 'var(--border)'}`,
                          background: selected ? 'rgba(99,102,241,0.08)' : 'var(--bg-primary)',
                          cursor: 'pointer',
                          display: 'flex', flexDirection: 'column', alignItems: 'center', gap: '8px',
                          position: 'relative',
                          transition: 'var(--transition)',
                        }}
                      >
                        <cat.icon size={26} color={selected ? 'var(--color-primary)' : 'var(--text-muted)'} />
                        <span style={{ fontSize: '11px', fontWeight: 600, color: selected ? 'var(--color-primary)' : 'var(--text-muted)' }}>{cat.name}</span>
                        <AnimatePresence>
                          {selected && (
                            <motion.div initial={{ scale: 0 }} animate={{ scale: 1 }} exit={{ scale: 0 }}
                              style={{ position: 'absolute', top: -6, right: -6, width: 18, height: 18, borderRadius: '50%', background: 'var(--gradient)', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
                              <Check size={10} color="white" />
                            </motion.div>
                          )}
                        </AnimatePresence>
                      </motion.button>
                    )
                  })}
                </div>

                <div style={{ display: 'flex', gap: '12px' }}>
                  <button onClick={goBack} className="btn btn-secondary" style={{ flex: 1, padding: '13px' }}>
                    <ArrowLeft size={16} /> Back
                  </button>
                  <button onClick={goNext} className="btn btn-primary" style={{ flex: 2, padding: '13px' }}>
                    Next <ArrowRight size={16} />
                  </button>
                </div>
              </div>
            </motion.div>
          )}

          {/* Step 2 — Brands */}
          {step === 2 && (
            <motion.div key="brands" custom={dir} variants={slideVariants} initial="enter" animate="center" exit="exit" transition={{ duration: 0.35, ease: [0.22, 1, 0.36, 1] }}>
              <div className="card" style={{ padding: '36px' }}>
                <h2 style={{ fontSize: '20px', fontWeight: 700, marginBottom: '8px' }}>Preferred brands</h2>
                <p style={{ color: 'var(--text-muted)', marginBottom: '24px' }}>Select the brands you trust.</p>

                <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: '10px', marginBottom: '28px' }}>
                  {BRANDS.map(brand => {
                    const selected = selectedBrands.includes(brand.name)
                    const initial = brand.name[0]
                    return (
                      <motion.button
                        key={brand.name}
                        whileHover={{ scale: 1.03 }}
                        whileTap={{ scale: 0.97 }}
                        onClick={() => toggleBrand(brand.name)}
                        style={{
                          padding: '14px 12px',
                          borderRadius: 'var(--radius-md)',
                          border: `2px solid ${selected ? 'var(--color-primary)' : 'var(--border)'}`,
                          background: selected ? 'rgba(99,102,241,0.08)' : 'var(--bg-primary)',
                          cursor: 'pointer',
                          display: 'flex', alignItems: 'center', gap: '10px',
                          transition: 'var(--transition)',
                        }}
                      >
                        <div style={{
                          width: 32, height: 32,
                          borderRadius: '8px',
                          background: selected ? 'var(--gradient)' : brand.color,
                          display: 'flex', alignItems: 'center', justifyContent: 'center',
                          color: 'white',
                          fontSize: '13px', fontWeight: 800,
                          flexShrink: 0,
                        }}>
                          {initial}
                        </div>
                        <span style={{ fontSize: '13px', fontWeight: 600, color: selected ? 'var(--color-primary)' : 'var(--text-secondary)' }}>
                          {brand.name}
                        </span>
                        {selected && <Check size={14} color="var(--color-primary)" style={{ marginLeft: 'auto' }} />}
                      </motion.button>
                    )
                  })}
                </div>

                <div style={{ display: 'flex', gap: '12px' }}>
                  <button onClick={goBack} className="btn btn-secondary" style={{ flex: 1, padding: '13px' }}>
                    <ArrowLeft size={16} /> Back
                  </button>
                  <motion.button
                    whileHover={{ scale: 1.01 }} whileTap={{ scale: 0.99 }}
                    onClick={handleFinish}
                    disabled={isSubmitting}
                    className="btn btn-primary"
                    style={{ flex: 2, padding: '13px' }}
                  >
                    {isSubmitting ? 'Finding picks…' : <><Sparkles size={16} /> Get my recommendations</>}
                  </motion.button>
                </div>
              </div>
            </motion.div>
          )}

          {/* Step 3 — Results */}
          {step === 3 && (
            <motion.div key="results" custom={dir} variants={slideVariants} initial="enter" animate="center" exit="exit" transition={{ duration: 0.35, ease: [0.22, 1, 0.36, 1] }}>
              <div style={{ textAlign: 'center', marginBottom: '28px' }}>
                <motion.div initial={{ scale: 0 }} animate={{ scale: 1 }} transition={{ type: 'spring', stiffness: 200, damping: 15 }}
                  style={{ marginBottom: '16px', display: 'flex', justifyContent: 'center' }}>
                  <div style={{ width: 64, height: 64, borderRadius: '20px', background: 'var(--gradient)', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
                    <Sparkles size={30} color="white" />
                  </div>
                </motion.div>
                <h2 style={{ fontSize: '24px', fontWeight: 800, marginBottom: '8px' }}>Your personalized picks</h2>
                {llmText ? (
                  <p style={{ color: 'var(--text-muted)', maxWidth: '500px', margin: '0 auto', lineHeight: 1.6 }} className={llmText ? '' : 'cursor'}>
                    {llmText}
                  </p>
                ) : (
                  <p className="pulse-soft" style={{ color: 'var(--text-muted)' }}>AI is crafting your welcome message…</p>
                )}
              </div>

              <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(240px, 1fr))', gap: '16px', marginBottom: '28px' }}>
                {recs.map((item, i) => (
                  <ProductCard key={item.product.id} product={item.product} index={i} />
                ))}
              </div>

              <motion.button
                whileHover={{ scale: 1.01 }} whileTap={{ scale: 0.99 }}
                onClick={() => navigate('/')}
                className="btn btn-primary"
                style={{ width: '100%', padding: '14px', fontSize: '15px' }}
              >
                Explore all products <ArrowRight size={16} />
              </motion.button>
            </motion.div>
          )}
        </AnimatePresence>
      </div>
    </div>
  )
}
