import React, { useEffect, useMemo, useState } from 'react'
import PracticeItemRow from './PracticeItemRow.jsx'
import { getPlan, savePlan } from '../api/planApi.js'

function clonePlan(plan) {
  return {
    ...plan,
    items: plan.items.map(item => ({ ...item }))
  }
}

function plansMatch(firstPlan, secondPlan) {
  return JSON.stringify(firstPlan) === JSON.stringify(secondPlan)
}

function getWeeklyTotal(items) {
  return items.reduce((total, item) => {
    const minutes = Number(item.minutes)
    return total + (Number.isFinite(minutes) ? minutes : 0)
  }, 0)
}

function validatePlan(plan) {
  for (const [index, item] of plan.items.entries()) {
    if (!item.name.trim()) return `Add a name for practice item ${index + 1}.`

    const minutes = Number(item.minutes)
    if (String(item.minutes).trim() === '' || !Number.isInteger(minutes) || minutes < 0) {
      return `Minutes for practice item ${index + 1} must be a whole number of zero or more.`
    }
  }

  return null
}

function preparePlanForSave(plan) {
  return {
    ...plan,
    items: plan.items.map(item => ({ ...item, minutes: Number(item.minutes) }))
  }
}

export default function PlanBuilderModal({ studentId, onClose }) {
  const [savedPlan, setSavedPlan] = useState(null)
  const [draftPlan, setDraftPlan] = useState(null)
  const [loading, setLoading] = useState(true)
  const [loadError, setLoadError] = useState(null)
  const [saveError, setSaveError] = useState(null)
  const [saveMessage, setSaveMessage] = useState(null)
  const [saving, setSaving] = useState(false)
  const [reloadCount, setReloadCount] = useState(0)

  useEffect(() => {
    let isCurrent = true
    setLoading(true)
    setLoadError(null)

    getPlan(studentId)
      .then(loadedPlan => {
        if (!isCurrent) return
        const savedCopy = clonePlan(loadedPlan)
        setSavedPlan(savedCopy)
        setDraftPlan(clonePlan(savedCopy))
      })
      .catch(() => {
        if (!isCurrent) return
        setLoadError('We could not load this practice plan. Check your connection and try again.')
      })
      .finally(() => {
        if (isCurrent) setLoading(false)
      })

    return () => { isCurrent = false }
  }, [studentId, reloadCount])

  const hasUnsavedChanges = Boolean(
    savedPlan && draftPlan && !plansMatch(savedPlan, draftPlan)
  )
  const totalMinutes = useMemo(
    () => getWeeklyTotal(draftPlan?.items ?? []),
    [draftPlan]
  )

  function handleChange(itemId, field, value) {
    setSaveError(null)
    setSaveMessage(null)
    setDraftPlan(currentPlan => ({
      ...currentPlan,
      items: currentPlan.items.map(item => (
        item.id === itemId ? { ...item, [field]: value } : item
      ))
    }))
  }

  function handleAdd() {
    setSaveError(null)
    setSaveMessage(null)
    setDraftPlan(currentPlan => ({
      ...currentPlan,
      items: [
        ...currentPlan.items,
        {
          id: `it_${Date.now()}_${Math.random().toString(36).slice(2)}`,
          name: '',
          minutes: '',
          day: 'Mon',
          note: ''
        }
      ]
    }))
  }

  function handleDelete(itemId) {
    setSaveError(null)
    setSaveMessage(null)
    setDraftPlan(currentPlan => ({
      ...currentPlan,
      items: currentPlan.items.filter(item => item.id !== itemId)
    }))
  }

  async function handleSave() {
    if (!draftPlan || saving) return

    const validationError = validatePlan(draftPlan)
    if (validationError) {
      setSaveMessage(null)
      setSaveError(validationError)
      return
    }

    setSaving(true)
    setSaveError(null)
    setSaveMessage(null)

    try {
      const updatedPlan = await savePlan(studentId, preparePlanForSave(draftPlan))
      const savedCopy = clonePlan(updatedPlan)
      setSavedPlan(savedCopy)
      setDraftPlan(clonePlan(savedCopy))
      setSaveMessage('Practice plan saved.')
    } catch {
      setSaveError('Your changes have not been saved. Please check your connection and try again.')
    } finally {
      setSaving(false)
    }
  }

  return (
    <div style={overlay}>
      <div style={sheet} role="dialog" aria-modal="true" aria-labelledby="practice-plan-title">
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <h2 id="practice-plan-title" style={{ margin: 0 }}>Practice plan</h2>
          <span style={{ color: hasUnsavedChanges ? '#9a5b00' : '#55715a', fontSize: 13 }}>
            {hasUnsavedChanges ? 'Unsaved changes' : 'All changes saved'}
          </span>
        </div>

        {loading ? (
          <p>Loading…</p>
        ) : loadError ? (
          <div style={{ marginTop: 12 }} role="alert">
            <p style={{ color: '#a33' }}>{loadError}</p>
            <button onClick={() => setReloadCount(count => count + 1)}>Try again</button>
            <button style={{ marginLeft: 8 }} onClick={onClose}>Cancel</button>
          </div>
        ) : (
          <div style={{ marginTop: 12 }}>
            {draftPlan.items.map(item => (
              <PracticeItemRow
                key={item.id}
                item={item}
                onChange={handleChange}
                onDelete={handleDelete}
                disabled={saving}
              />
            ))}

            <button style={{ marginTop: 8 }} onClick={handleAdd} disabled={saving}>+ Add item</button>

            <div style={{ marginTop: 12, fontSize: 13, color: '#444' }}>
              Weekly total: <strong>{totalMinutes} min</strong>
            </div>

            {saveError ? <p role="alert" style={{ color: '#a33', marginBottom: 0 }}>{saveError}</p> : null}
            {saveMessage ? <p role="status" style={{ color: '#27633a', marginBottom: 0 }}>{saveMessage}</p> : null}

            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: 8, marginTop: 20 }}>
              <button onClick={onClose} disabled={saving}>Cancel</button>
              <button onClick={handleSave} disabled={!hasUnsavedChanges || saving}>
                {saving ? 'Saving…' : 'Save plan'}
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  )
}

const overlay = {
  position: 'fixed', inset: 0, background: 'rgba(0,0,0,0.35)',
  display: 'flex', alignItems: 'flex-start', justifyContent: 'center', paddingTop: 60
}
const sheet = {
  background: '#fff', borderRadius: 10, padding: 20, width: 640, maxWidth: '92vw',
  boxShadow: '0 10px 40px rgba(0,0,0,0.2)'
}
