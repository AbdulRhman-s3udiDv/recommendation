import { useState } from 'react'
import { motion } from 'framer-motion'
import { Star } from 'lucide-react'

export default function StarRating({ value = 0, onRate, size = 16, readonly = false }) {
  const [hovered, setHovered] = useState(0)

  const display = hovered || value

  return (
    <div style={{ display: 'flex', gap: '2px' }}>
      {[1, 2, 3, 4, 5].map(star => (
        <motion.button
          key={star}
          whileHover={readonly ? {} : { scale: 1.2 }}
          whileTap={readonly ? {} : { scale: 0.9 }}
          onMouseEnter={() => !readonly && setHovered(star)}
          onMouseLeave={() => !readonly && setHovered(0)}
          onClick={() => !readonly && onRate?.(star)}
          style={{
            background: 'none',
            border: 'none',
            cursor: readonly ? 'default' : 'pointer',
            padding: '1px',
            display: 'flex',
          }}
        >
          <Star
            size={size}
            fill={star <= display ? '#F59E0B' : 'none'}
            stroke={star <= display ? '#F59E0B' : '#CBD5E1'}
            strokeWidth={1.5}
          />
        </motion.button>
      ))}
    </div>
  )
}
