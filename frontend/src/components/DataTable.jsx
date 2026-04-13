import React from 'react'

export default function DataTable({ data = [], columns = [] }) {
  return (
    <div className="table-wrap">
      <table>
        <thead>
          <tr>
            {columns.map(col => <th key={col}>{col}</th>)}
          </tr>
        </thead>
        <tbody>
          {data.length === 0 ? (
            <tr><td colSpan={columns.length}>No data</td></tr>
          ) : (
            data.map((row, i) => (
              <tr key={row.id || i}>
                {columns.map(c => <td key={c}>{row[c] ?? ''}</td>)}
              </tr>
            ))
          )}
        </tbody>
      </table>
    </div>
  )
}
