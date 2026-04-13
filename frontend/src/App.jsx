import React, { useEffect, useState } from 'react'
import DataTable from './components/DataTable'

export default function App() {
  const [visits, setVisits] = useState([])
  const [prescriptions, setPrescriptions] = useState([])
  const [reminders, setReminders] = useState([])

  useEffect(() => {
    fetch('/visits')
      .then(r => r.json())
      .then(setVisits)
      .catch(() => setVisits([]))

    fetch('/prescriptions')
      .then(r => r.json())
      .then(setPrescriptions)
      .catch(() => setPrescriptions([]))

    fetch('/reminders')
      .then(r => r.json())
      .then(setReminders)
      .catch(() => setReminders([]))
  }, [])

  return (
    <div className="container">
      <h1>Newborn Care Tracker</h1>
      <section>
        <h2>Visits</h2>
        <DataTable data={visits} columns={["id","baby_name","doctor","scheduled_at","notes"]} />
      </section>

      <section>
        <h2>Prescriptions</h2>
        <DataTable data={prescriptions} columns={["id","baby_name","medication","dosage","issued_at","cloud_url"]} />
      </section>

      <section>
        <h2>Reminders</h2>
        <DataTable data={reminders} columns={["id","baby_name","message","remind_at"]} />
      </section>
    </div>
  )
}
