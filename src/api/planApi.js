import { seedPlans, assignedStudents } from '../data/seed.js'

const db = {
  plans: JSON.parse(JSON.stringify(seedPlans)),
  assigned: assignedStudents.map(student => student.id)
}

const LATENCY = 350

function wait(milliseconds) {
  return new Promise(resolve => setTimeout(resolve, milliseconds))
}

function maybeFail() {
  if (Math.random() < 0.15) {
    throw new Error('network hiccup')
  }
}

function copyPlan(plan) {
  return JSON.parse(JSON.stringify(plan))
}

export async function getPlan(studentId) {
  await wait(LATENCY)
  maybeFail()
  const plan = db.plans[studentId]

  if (!plan) {
    return { studentId, templateId: null, items: [] }
  }

  return copyPlan(plan)
}

export async function savePlan(studentId, nextPlan) {
  await wait(LATENCY)
  maybeFail()

  const savedPlan = {
    studentId,
    templateId: nextPlan.templateId ?? null,
    items: nextPlan.items.map(item => ({ ...item }))
  }

  db.plans[studentId] = copyPlan(savedPlan)
  return copyPlan(savedPlan)
}

export async function applyToAssigned(templateId, item, studentIds) {
  await wait(LATENCY)
  maybeFail()

  if (!templateId) throw new Error('A template is required before applying changes.')
  if (!Array.isArray(studentIds) || studentIds.length === 0) {
    throw new Error('Choose at least one assigned student.')
  }

  const selectedStudentIds = new Set(studentIds)
  db.assigned.forEach(studentId => {
    if (!selectedStudentIds.has(studentId)) return

    const plan = db.plans[studentId]
    if (!plan || plan.templateId !== templateId) return

    const matchingItem = plan.items.find(existingItem => existingItem.id === item.id)
    if (matchingItem) Object.assign(matchingItem, item)
  })

  return { ok: true }
}
