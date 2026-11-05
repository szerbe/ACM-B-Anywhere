import { useState } from 'react'
import './App.css'

import { Map, setWorkerUrl } from 'maplibre-gl'
import workerUrl from 'maplibre-gl/dist/maplibre-gl-worker.mjs?worker&url'
import 'maplibre-gl/dist/maplibre-gl.css'

setWorkerUrl(workerUrl)




function App() {
  const [start, setStart] = useState('')
  const [end, setEnd] = useState('')
  const map = {}

  //initializeMap()
  function findRoute() {
    if (start && end) {
      alert(`Finding route from ${start} to ${end}`)
    } else {
      alert('Please select a start and end location.')
    }
  }

  function initializeMap(){
    map = new Map({
      container: 'map',
      style: 'https://tiles.openfreemap.org/styles/liberty',
      center: [13.388, 52.517],
      zoom: 9.5,
    })
  }
  
  function updateMap(){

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
          <form>
            <label for="start">Start:</label><br></br>
            <input id='start' value={start} onChange={(e) => setStart(e.target.value)} type='text' placeholder="Where are you starting?"></input>
            <p>to</p>
            <label for="dest">Destination:</label><br></br>
            <input id='dest' value={end} onChange={(e) => setEnd(e.target.value)} type='text' placeholder="Where do you want to go?"></input>
          </form>
        </div>

        <button onClick={findRoute}>Find Route</button>
      </section>

      <section className="map-container">
        {/*<div id="map" style="height: 500px"></div>*/}
      </section>
    </main>
  )
}

export default App