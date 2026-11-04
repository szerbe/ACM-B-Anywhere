import { useState } from 'react'
import './App.css'

function App() {
  const [start, setStart] = useState('')
  const [end, setEnd] = useState('')

  function findRoute() {
    if (start && end) {
      alert(`Finding route from ${start} to ${end}`)
    } else {
      alert('Please select a start and end location.')
    }
  }

  return (
    <main>
      <section id="spacer"></section>
      <header>
        <h1>BU Bus System</h1>
        <p>Find the best way to get around Binghamton University!</p>
      </header>

      <section className="route-search">
        <div className="location-inputs">
          {/*
          <select value={start} onChange={(e) => setStart(e.target.value)}>
            <option value="">Start</option>
            <option value="University Union">University Union</option>
            <option value="Science Library">Science Library</option>
            <option value="Hinman">Hinman</option>
          </select>

          <select value={end} onChange={(e) => setEnd(e.target.value)}>
            <option value="">End</option>
            <option value="University Union">University Union</option>
            <option value="Science Library">Science Library</option>
            <option value="Hinman">Hinman</option>
          </select>
          */}
          <input value={start} onChange={(e) => setStart(e.target.value)} type='text' placeholder="Where are you starting?"></input>
          <p>to</p>
          <input value={end} onChange={(e) => setEnd(e.target.value)} type='text' placeholder="Where do you want to go?"></input>
        </div>

        <button onClick={findRoute}>Find Route</button>
      </section>

      <section className="map-container">
        <p>Map</p>
      </section>
    </main>
  )
}

export default App