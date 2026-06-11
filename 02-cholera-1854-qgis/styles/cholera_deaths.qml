<!DOCTYPE qgis PUBLIC 'http://mrcc.com/qgis.dtd' 'SYSTEM'>
<qgis styleCategories="Symbology" version="3.28.0">
  <renderer-v2 type="graduatedSymbol" attr="Count" graduatedMethod="GraduatedSize" symbollevels="0" forceraster="0" enableorderby="0">
    <ranges>
      <range lower="1.000000" upper="2.000000" symbol="0" label="1 - 2 deaths" render="true"/>
      <range lower="2.000000" upper="4.000000" symbol="1" label="3 - 4 deaths" render="true"/>
      <range lower="4.000000" upper="8.000000" symbol="2" label="5 - 8 deaths" render="true"/>
      <range lower="8.000000" upper="20.000000" symbol="3" label="9+ deaths" render="true"/>
    </ranges>
    <symbols>
      <symbol type="marker" name="0" alpha="0.7" clip_to_extent="1" force_rhr="0">
        <layer class="SimpleMarker" enabled="1" locked="0" pass="0">
          <prop k="name" v="circle"/>
          <prop k="color" v="0,0,0,255"/>
          <prop k="outline_color" v="255,255,255,200"/>
          <prop k="outline_width" v="0.2"/>
          <prop k="size" v="1.6"/>
          <prop k="size_unit" v="MM"/>
        </layer>
      </symbol>
      <symbol type="marker" name="1" alpha="0.7" clip_to_extent="1" force_rhr="0">
        <layer class="SimpleMarker" enabled="1" locked="0" pass="0">
          <prop k="name" v="circle"/>
          <prop k="color" v="0,0,0,255"/>
          <prop k="outline_color" v="255,255,255,200"/>
          <prop k="outline_width" v="0.2"/>
          <prop k="size" v="2.6"/>
          <prop k="size_unit" v="MM"/>
        </layer>
      </symbol>
      <symbol type="marker" name="2" alpha="0.7" clip_to_extent="1" force_rhr="0">
        <layer class="SimpleMarker" enabled="1" locked="0" pass="0">
          <prop k="name" v="circle"/>
          <prop k="color" v="0,0,0,255"/>
          <prop k="outline_color" v="255,255,255,200"/>
          <prop k="outline_width" v="0.2"/>
          <prop k="size" v="3.8"/>
          <prop k="size_unit" v="MM"/>
        </layer>
      </symbol>
      <symbol type="marker" name="3" alpha="0.7" clip_to_extent="1" force_rhr="0">
        <layer class="SimpleMarker" enabled="1" locked="0" pass="0">
          <prop k="name" v="circle"/>
          <prop k="color" v="0,0,0,255"/>
          <prop k="outline_color" v="255,255,255,200"/>
          <prop k="outline_width" v="0.2"/>
          <prop k="size" v="5.2"/>
          <prop k="size_unit" v="MM"/>
        </layer>
      </symbol>
    </symbols>
  </renderer-v2>
  <blendMode>0</blendMode>
  <featureBlendMode>0</featureBlendMode>
  <layerGeometryType>0</layerGeometryType>
</qgis>
