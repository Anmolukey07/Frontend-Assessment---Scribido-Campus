import React from 'react'
import { assignedStudents } from '../data/seed.js'

// Little status strip that reminds the instructor edits fan out to the studio.
// NB: this only reflects minutes edits — adds/deletes don't propagate (see modal).
export default function ApplyToAssigned({ templateId, lastPropagated }) {
  return (
    <div style={{ marginTop: 12, padding: 8, background: '#f4f6ff', borderRadius: 6, fontSize: 12 }}>
      <strong>Template {templateId || '—'}</strong> applies to {assignedStudents.length} assigned students:
      <span> {assignedStudents.map(s => s.name).join(', ')}</span>
      {lastPropagated ? (
        <div style={{ color: '#3355bb', marginTop: 4 }}>
          Last propagated: “{lastPropagated}”
        </div>
      ) : null}
    </div>
  )
}
