// Seed data for the Crescendo Academy practice plan builder.
// Pulled from a fixtures dump ages ago, tweaked by hand since.

export const assignedStudents = [
  { id: 'stu_1', name: 'Mika Torenn', instrument: 'Violin' },
  { id: 'stu_2', name: 'Dev Okonkwo', instrument: 'Piano' },
  { id: 'stu_3', name: 'Lena Farr', instrument: 'Cello' }
]

// The one plan we actually edit in the demo (stu_1).
export const seedPlans = {
  stu_1: {
    studentId: 'stu_1',
    trainerId: 'trn_44', // legacy: instructors used to be "trainers"
    templateId: 'tmpl_default',
    items: [
      { id: 'it_1', name: 'B-flat major scale', minutes: 10, day: 'Mon', note: 'metronome 72' },
      { id: 'it_2', name: 'Kreutzer Etude No. 2', minutes: 20, day: 'Tue', note: '' },
      { id: 'it_3', name: 'Vivaldi Concerto in A minor', minutes: 25, day: 'Thu', note: 'first movement' },
      { id: 'it_4', name: 'Sight reading', minutes: 15, day: 'Fri', note: '' },
      { id: 'it_5', name: 'Long tones', minutes: 8, day: 'Sat', note: 'focus on bow' }
    ]
  }
}

export const DAYS = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
