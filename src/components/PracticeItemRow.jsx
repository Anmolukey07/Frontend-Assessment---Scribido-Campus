import React from 'react'
import { DAYS } from '../data/seed.js'

export default function PracticeItemRow({ item, onChange, onDelete, disabled }) {
  return (
    <div style={{ display: 'flex', gap: 8, alignItems: 'center', marginBottom: 6 }}>
      <input
        style={{ flex: 2 }}
        placeholder="Piece / exercise"
        value={item.name || ''}
        disabled={disabled}
        onChange={event => onChange(item.id, 'name', event.target.value)}
      />

      <input
        style={{ width: 64 }}
        type="number"
        min="0"
        step="1"
        placeholder="min"
        value={item.minutes ?? ''}
        disabled={disabled}
        onChange={event => onChange(item.id, 'minutes', event.target.value)}
      />

      <select
        value={item.day || 'Mon'}
        disabled={disabled}
        onChange={event => onChange(item.id, 'day', event.target.value)}
      >
        {DAYS.map(day => (
          <option key={day} value={day}>{day}</option>
        ))}
      </select>

      <input
        style={{ flex: 2 }}
        placeholder="note (optional)"
        value={item.note || ''}
        disabled={disabled}
        onChange={event => onChange(item.id, 'note', event.target.value)}
      />

      <button onClick={() => onDelete(item.id)} title="Remove practice item" aria-label="Remove practice item" disabled={disabled}>×</button>
    </div>
  )
}
