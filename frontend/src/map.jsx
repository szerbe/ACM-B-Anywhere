import { useEffect, useRef , useState} from 'react';
import { Map, Marker, setWorkerUrl } from 'maplibre-gl'
import workerUrl from 'maplibre-gl/dist/maplibre-gl-worker.mjs?worker&url'

setWorkerUrl(workerUrl)

export default function BingMap({sLng,sLat,eLng,eLat}){        /*Lesson: When using any external APIs/widgets, use useEffect.*/
  const ref = useRef(null); /*source: https://react.dev/learn/synchronizing-with-effects*/

  useEffect(()=>{           /*Usage: keep outside App and ensure ref remains intact*/
      const map = new Map({             /*From https://openfreemap.org/quick_start/*/
          container: ref.current,
          style: 'https://tiles.openfreemap.org/styles/liberty',
          center: [-75.9677,42.0893],
          zoom: 14,
      });
      const startmarker = new Marker()
        .setLngLat([sLng,sLat])
        .addTo(map);
      const endmarker = new Marker()
        .setLngLat([eLng,eLat])
        .addTo(map);
  },[sLng,sLat,eLng,eLat]);
  return <div ref={ref} id ="map-map"/>;    /*ref and map-map terms can be renamed, but must stay consistent*/
}
