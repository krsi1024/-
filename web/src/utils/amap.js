import AMapLoader from '@amap/amap-jsapi-loader'

window._AMapSecurityConfig = {
  securityJsCode: '297a82436b4f8611de61955c86be42ea',
}

let AMapInstance = null

export async function loadAMap() {
  if (AMapInstance) return AMapInstance
  AMapInstance = await AMapLoader.load({
    key: 'cbd839008ae93303d42941a337095df0',
    version: '2.0',
    plugins: ['AMap.Walking', 'AMap.Geocoder', 'AMap.PlaceSearch', 'AMap.AutoComplete']
  })
  return AMapInstance
}
