import { useState } from 'react'
import './App.css'


function App() {
  const [start, setStart] = useState("")
  const [dest, setDest] = useState("")

  return (
    <>
      <section id="main">
        <div>
          <h1>BU Bus System</h1>
          <p> Find the best way to get around Binghamton University! </p>
          <h3>Supports BCTransit and OCCT buses.</h3>
        </div>
      </section>

      <div className="ticks"></div>

      <section id="dataIn">
        <div id="routeSelection">
          <input type="text" id="startIn" name="startIn" placeholder = "Where are you starting?"></input>
          <p> to </p>
          <input type="text" id="destIn" name="destIn" placeholder = "Where do you want to go?"></input>
        </div>
        <div id="submitButton">
          <button
            type="button"
            className="submit button"
            /*onClick={() => setStart((count) => count + 1)}*/
          >
            Submit
          </button>
        </div>
      </section>

      <div className="ticks"></div>

      <section id="maps">
        <p>One Map goes here</p>
        <p>Another Map goes here</p>
      </section>

      <div className="ticks"></div>
      <section id="bottomSpacer"></section>
    </>
  )
}

export default App
