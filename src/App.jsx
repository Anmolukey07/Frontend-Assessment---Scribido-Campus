import React, { useState } from 'react'
import PlanBuilderModal from './components/PlanBuilderModal.jsx'
import { assignedStudents } from './data/seed.js'

export default function App() {
  const [open, setOpen] = useState(false)
  const [activeStudent, setActiveStudent] = useState('stu_1')

  const student = assignedStudents.find(assignedStudent => assignedStudent.id === activeStudent)

  return (
    <div style={{ fontFamily: 'system-ui, sans-serif', padding: 24, maxWidth: 760 }}>
      <h1>Crescendo Academy</h1>
      <p style={{ color: '#555' }}>
        Instructor console — weekly practice plans
      </p>

      <div style={{ border: '1px solid #ddd', borderRadius: 8, padding: 16, marginTop: 16 }}>
        <h3 style={{ marginTop: 0 }}>{student ? student.name : activeStudent}</h3>
        <div style={{ color: '#777', fontSize: 13 }}>
          {student ? student.instrument : ''} · assigned to your studio
        </div>
        <button style={{ marginTop: 12 }} onClick={() => setOpen(true)}>
          Edit practice plan
        </button>
      </div>

      <div style={{ marginTop: 24 }}>
        <h4>Also in your studio</h4>
        <ul>
          {assignedStudents.map(assignedStudent => (
            <li key={assignedStudent.id}>
              <button
                onClick={() => setActiveStudent(assignedStudent.id)}
                disabled={assignedStudent.id === activeStudent}
                style={{ padding: 0, border: 0, background: 'none', color: '#2255aa', cursor: 'pointer' }}
              >
                {assignedStudent.name} — {assignedStudent.instrument}
              </button>
            </li>
          ))}
        </ul>
      </div>

      {open && (
        <PlanBuilderModal key={activeStudent} studentId={activeStudent} onClose={() => setOpen(false)} />
      )}
    </div>
  )
}
