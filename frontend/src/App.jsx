import { useState } from 'react'
import './App.css'
import { useEffect, useRef } from 'react';
import { Map, setWorkerUrl } from 'maplibre-gl'
import workerUrl from 'maplibre-gl/dist/maplibre-gl-worker.mjs?worker&url'
import 'maplibre-gl/dist/maplibre-gl.css'

setWorkerUrl(workerUrl)

function BeginMap(){        /*Lesson: When using any external APIs/widgets, use useEffect.*/
  const ref = useRef(null); /*source: https://react.dev/learn/synchronizing-with-effects*/
  useEffect(()=>{           /*Usage: keep outside App and ensure ref remains intact*/
      new Map({             /*From https://openfreemap.org/quick_start/*/
          container: ref.current,
          style: 'https://tiles.openfreemap.org/styles/liberty',
          center: [-75.9677,42.0893],
          zoom: 14,
      });
  },[]);
  return <div ref={ref} id ="map-map"/>;    /*ref and map-map terms can be renamed, but must stay consistent*/
}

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
        <h1>BU Student Map System</h1>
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
          <input value={start} onChange={(e) => setStart(e.target.value)} type='text' placeholder="Where are you starting?"/>
          <p>to</p>
          <input value={end} onChange={(e) => setEnd(e.target.value)} type='text' placeholder="Where do you want to go?"/>
        </div>

        <button onClick={findRoute}>Find Route</button>
      </section>

      <section className="map-container">
          <BeginMap/>
      </section>
    </main>
  )
}

export default App