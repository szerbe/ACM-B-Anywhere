import { useEffect, useRef , useState} from 'react';
import { Map, Marker, setWorkerUrl } from 'maplibre-gl';
import workerUrl from 'maplibre-gl/dist/maplibre-gl-worker.mjs?worker&url';

setWorkerUrl(workerUrl)

export default function BingMap({sLng,sLat,eLng,eLat,/*sroute,droute*/}){        /*Lesson: When using any external APIs/widgets, use useEffect.*/
  const ref = useRef(null); /*source: https://react.dev/learn/synchronizing-with-effects*/

  useEffect(()=>{           /*Usage: keep outside App and ensure ref remains intact*/
      const map = new Map({             /*From https://openfreemap.org/quick_start/*/
          container: ref.current,
          style: 'https://tiles.openfreemap.org/styles/liberty',
          center: [-75.9685735,42.0878788],
          zoom: 14,
      });
      const startmarker = new Marker()
        .setLngLat([sLng,sLat])
        .addTo(map);
      const endmarker = new Marker()
        .setLngLat([eLng,eLat])
        .addTo(map);
      const startTrip = {
        'type': 'FeatureCollection',
        'features': [
          {
            'type':'Feature',
            'geometry':{
              'type': 'LineString',
              'properties': {},
              'coordinates':[//sroute
                [-75.9685735, 42.0878788],
                [-75.967960, 42.087776],
                [-75.967530, 42.087479],
                [-75.967476, 42.087280],
                [-75.9671793, 42.0870793]
              ]}}]
      }
      const destTrip = {
        'type': 'FeatureCollection',
        'features': [
          {
            'type':'Feature',
            'geometry':{
              'type': 'LineString',
              'properties': {},
              'coordinates':[ //droute
                [-76.002971, 42.093211],
                [-76.003084, 42.093395],
                [-76.002456, 42.093550],
                [-76.002436, 42.094128],
                [-76.001137, 42.094236],
                [-76.001838,42.093673]
              ]}}]
      }
      map.on('load', ()=>{
        map.addSource('startLineString', {
          'type':'geojson',
          'data': startTrip
        });
        map.addSource('destLineString', {
          'type':'geojson',
          'data': destTrip
        });
        map.addLayer({
          'id': 'sLineString',
          'type': 'line',
          'source': 'startLineString',
          'layout':{
            'line-join': 'round',
            'line-cap': 'round'
          },
          'paint': {
            'line-color': '#BF93E4',
            'line-width': 5
          }
        });
        map.addLayer({
          'id': 'dLineString',
          'type': 'line',
          'source': 'destLineString',
          'layout':{
            'line-join': 'round',
            'line-cap': 'round'
          },
          'paint': {
            'line-color': '#93BFE4',
            'line-width': 5
          }
        });
      });
  },[sLng,sLat,eLng,eLat,/*sroute,droute*/]);
  return <div ref={ref} id ="map-map"/>;    /*ref and map-map terms can be renamed, but must stay consistent*/
}
