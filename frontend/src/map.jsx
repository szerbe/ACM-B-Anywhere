import { useEffect, useRef , useState} from 'react';
import { Map, Marker, setWorkerUrl } from 'maplibre-gl';
import workerUrl from 'maplibre-gl/dist/maplibre-gl-worker.mjs?worker&url';

setWorkerUrl(workerUrl)

export default function BingMap({sLng,sLat,eLng,eLat,route}){        /*Lesson: When using any external APIs/widgets, use useEffect.*/
  const ref = useRef(null); /*source: https://react.dev/learn/synchronizing-with-effects*/

  useEffect(()=>{           /*Usage: keep outside App and ensure ref remains intact*/
      const map = new Map({             /*From https://openfreemap.org/quick_start/*/
          container: ref.current,
          style: 'https://tiles.openfreemap.org/styles/liberty',
          center: [-75.9685735,42.0878788],
          zoom: 14,
      });
      const startmarker = new Marker({ color: "#00FF00" })
        .setLngLat([sLng,sLat])
        .addTo(map);
      const endmarker = new Marker({ color: "#ff0000" })
        .setLngLat([eLng,eLat])
        .addTo(map);
      const trip = {
        'type': 'FeatureCollection',
        'features': [
          {
            'type':'Feature',
            'geometry':{
              'type': 'LineString',
              'properties': {},
              'coordinates': route
            }}]
      }
      map.on('load', ()=>{
        map.addSource('tLineString', {
          'type':'geojson',
          'data': trip
        });
        map.addLayer({
          'id': 'tLineString',
          'type': 'line',
          'source': 'tLineString',
          'layout':{
            'line-join': 'round',
            'line-cap': 'round'
          },
          'paint': {
            'line-color': '#BF93E4',
            'line-width': 5
          }
        });
      });
  },[sLng,sLat,eLng,eLat,route]);
  return <div ref={ref} id ="map-map"/>;    /*ref and map-map terms can be renamed, but must stay consistent*/
}
