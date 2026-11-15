import { useState } from 'react'
import './App.css'
import BingMap from './map.jsx'

function App() {
  const [start, setStart] = useState('')
  const [end, setEnd] = useState('')
  const [sLng, setSLng] = useState(-75.9685735);
  const [sLat, setSLat] = useState(42.0878788);
  const [eLng, setELng] = useState(-75.9685735);
  const [eLat, setELat] = useState(42.0878788);
  //----------
  const routeData = async (url = "", data = {}) => {
      const response= await fetch(url, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(data)
      });
      return response.json();
    };
  //----------

  function findRoute() {
    if (start && end) {
      alert(`Finding route from ${start} to ${end}`)
      //alert(`${sLat} and ${sLng} for start lat and lng and ${eLat} and ${eLng} for end lat and lng`) //for debug
      //----------
        routeData('http://127.0.0.1/',
          {
            start: start,
            dest: end
          })
          .then(data => {
            console.log(data)
          })
          .catch(error => {
            console.error('Error:', error);
          });
      //----------
    } else {
      alert('Please select a start and end location.')
    }
  }
  function setLocs(e, isStart){
    if (isStart){
      setStart(e.target.value)
      //query db/json/etc... for coords (default of invalid or false) (query e.target.value)
      //query output
      // if(valid){
        //setSLng(-75.9677)
        //setSLat(42.0893)
      //}
      setSLng(-75.9685735)
      setSLat(42.0878788)
    }else{
      setEnd(e.target.value)
      //query output
      // if(valid){
        //setELng(-75.9677)
        //setELat(42.0893)
      //}
      setSLng(-76.001838)
      setSLat(42.093673)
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
          <BingMap sLng={sLng} sLat={sLat} eLng={eLng} eLat={eLat}/> {/*sroute={sRoute} droute={dRoute}*/}
      </section>
    </main>
  )
}

export default App