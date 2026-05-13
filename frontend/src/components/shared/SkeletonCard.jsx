export default function SkeletonCard({ height = 320 }) {
  return (
    <div style={{
      background: 'var(--bg-primary)',
      border: '1px solid var(--border)',
      borderRadius: 'var(--radius-lg)',
      overflow: 'hidden',
      height,
    }}>
      <div className="shimmer" style={{ height: '55%', width: '100%' }} />
      <div style={{ padding: '16px' }}>
        <div className="shimmer" style={{ height: 14, borderRadius: 8, marginBottom: 10, width: '60%' }} />
        <div className="shimmer" style={{ height: 12, borderRadius: 8, marginBottom: 8, width: '40%' }} />
        <div className="shimmer" style={{ height: 20, borderRadius: 8, marginBottom: 12, width: '50%' }} />
        <div className="shimmer" style={{ height: 12, borderRadius: 8, width: '80%' }} />
      </div>
    </div>
  )
}

export function SkeletonRow({ count = 5 }) {
  return (
    <div style={{ display: 'flex', gap: 16 }}>
      {Array.from({ length: count }).map((_, i) => (
        <div key={i} style={{ flexShrink: 0, width: 240 }}>
          <SkeletonCard height={300} />
        </div>
      ))}
    </div>
  )
}
