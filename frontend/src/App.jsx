import { useState } from 'react'
import './App.css'
import BingMap from './map.jsx'

function App() {
  const [start, setStart] = useState('')
  const [end, setEnd] = useState('')
  const [sLng, setSLng] = useState(-75.9677);
  const [sLat, setSLat] = useState(42.0893);
  const [eLng, setELng] = useState(-75.9677);
  const [eLat, setELat] = useState(42.0893);

  function findRoute() {
    if (start && end) {
      alert(`Finding route from ${start} to ${end}`)
      //alert(`${sLat} and ${sLng} for start lat and lng and ${eLat} and ${eLng} for end lat and lng`) //for debug
    } else {
      alert('Please select a start and end location.')
      //alert(`${sLat} and ${sLng} for start lat and lng and ${eLat} and ${eLng} for end lat and lng`) //for debug
    }
  }
  function setLocs(e, start){
    if (start){
      setStart(e.target.value)
      //query db/json/etc... for coords (default of invalid or false) (query e.target.value)
      // if(/*query output*/){
        setSLng(-75.9677)
        setSLat(42.0893)
      //}
      
    }else{
      setEnd(e.target.value)
      // if(/*query output*/){
        setELng(-75.9677)
        setELat(42.0893)
      //}
    }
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
          <input name = "startInput" value={start} onChange={(e) => setLocs(e,true)} type='text' placeholder="Where are you starting?"/>
          <p>to</p>
          <input name = "endInput" value={end} onChange={(e) => setLocs(e,false)} type='text' placeholder="Where do you want to go?"/>
        </div>
        <button onClick={findRoute}>Find Route</button>
      </section>

      <section className="map-container">
          <BingMap sLng={sLng} sLat={sLat} eLng={eLng} eLat={eLat}/>
      </section>
    </main>
  )
}

export default App