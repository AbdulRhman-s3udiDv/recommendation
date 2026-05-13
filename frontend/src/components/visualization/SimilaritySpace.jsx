import { useRef, useState, useEffect } from 'react'
import { Canvas, useFrame } from '@react-three/fiber'
import { OrbitControls, Stars, Text, Html } from '@react-three/drei'
import * as THREE from 'three'
import useProductStore from '../../stores/productStore'

const CATEGORY_COLORS = [
  '#6366F1', '#EC4899', '#06B6D4', '#10B981',
  '#F59E0B', '#8B5CF6', '#EF4444', '#3B82F6',
]

function ProductNode({ coord, onHover, isHovered }) {
  const meshRef = useRef()
  const color = CATEGORY_COLORS[(coord.category_id - 1) % CATEGORY_COLORS.length]
  const baseScale = 0.04 + Math.min((coord.rating_count || 10) / 500, 0.12)

  useFrame((_, delta) => {
    if (meshRef.current) {
      const target = isHovered ? baseScale * 2 : baseScale
      meshRef.current.scale.lerp(new THREE.Vector3(target, target, target), 0.1)
    }
  })

  return (
    <mesh
      ref={meshRef}
      position={[coord.x * 5, coord.y * 5, coord.z * 5]}
      onPointerOver={(e) => { e.stopPropagation(); onHover(coord) }}
      onPointerOut={() => onHover(null)}
      scale={[baseScale, baseScale, baseScale]}
    >
      <sphereGeometry args={[1, 16, 16]} />
      <meshStandardMaterial
        color={color}
        emissive={color}
        emissiveIntensity={isHovered ? 0.5 : 0.1}
        roughness={0.3}
        metalness={0.2}
      />
      {isHovered && (
        <Html distanceFactor={8} style={{ pointerEvents: 'none' }}>
          <div style={{
            background: 'rgba(255,255,255,0.95)',
            backdropFilter: 'blur(8px)',
            border: '1px solid rgba(99,102,241,0.3)',
            borderRadius: '8px',
            padding: '6px 12px',
            fontSize: '12px',
            fontWeight: 600,
            color: '#0F172A',
            whiteSpace: 'nowrap',
            boxShadow: '0 4px 12px rgba(0,0,0,0.15)',
          }}>
            {coord.name}
          </div>
        </Html>
      )}
    </mesh>
  )
}

function Scene({ coords }) {
  const [hovered, setHovered] = useState(null)

  return (
    <>
      <ambientLight intensity={0.4} />
      <directionalLight position={[10, 10, 5]} intensity={0.8} />
      <pointLight position={[-10, -10, -5]} intensity={0.3} color="#8B5CF6" />
      <Stars radius={80} depth={50} count={2000} factor={4} saturation={0} fade />
      <OrbitControls autoRotate autoRotateSpeed={0.4} enableZoom enablePan={false} />
      {coords.map((coord, i) => (
        <ProductNode
          key={coord.id}
          coord={coord}
          onHover={setHovered}
          isHovered={hovered?.id === coord.id}
        />
      ))}
    </>
  )
}

export default function SimilaritySpace() {
  const { similarityCoords, fetchSimilarityCoords, isLoadingCoords } = useProductStore()

  useEffect(() => { fetchSimilarityCoords() }, [fetchSimilarityCoords])

  return (
    <div style={{ position: 'relative', width: '100%', height: '100%', borderRadius: 'var(--radius-lg)', overflow: 'hidden' }}>
      {isLoadingCoords && (
        <div style={{
          position: 'absolute', inset: 0,
          display: 'flex', alignItems: 'center', justifyContent: 'center',
          background: '#0F172A', zIndex: 2,
        }}>
          <div style={{ textAlign: 'center', color: 'white' }}>
            <div className="pulse-soft" style={{ fontSize: '32px', marginBottom: '12px' }}>✨</div>
            <p style={{ fontSize: '14px', opacity: 0.7 }}>Computing similarity space…</p>
          </div>
        </div>
      )}
      <Canvas
        camera={{ position: [0, 0, 8], fov: 60 }}
        style={{ background: 'linear-gradient(135deg, #0F172A 0%, #1E1B4B 100%)' }}
      >
        {similarityCoords.length > 0 && <Scene coords={similarityCoords} />}
      </Canvas>

      {/* Legend */}
      <div style={{
        position: 'absolute',
        bottom: 16, left: 16,
        background: 'rgba(255,255,255,0.1)',
        backdropFilter: 'blur(8px)',
        borderRadius: 'var(--radius-md)',
        padding: '10px 14px',
        display: 'flex', flexDirection: 'column', gap: '6px',
      }}>
        {['Electronics','Clothing','Books','Home','Sports','Beauty','Toys','Auto'].map((cat, i) => (
          <div key={cat} style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
            <div style={{ width: 8, height: 8, borderRadius: '50%', background: CATEGORY_COLORS[i] }} />
            <span style={{ fontSize: '11px', color: 'rgba(255,255,255,0.8)', fontWeight: 500 }}>{cat}</span>
          </div>
        ))}
      </div>
    </div>
  )
}
