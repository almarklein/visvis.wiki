# The classes of Visvis 

Visvis knows two kinds of visualization objects: 
wibjects (widget objects) which have a position in screen coordinates, 
and wobjects (world objects) which reside in a scene represented by an 
Axes object. 

Most of the time, the wobjects represent the stuff we want 
to visualize, and wibjects help doing that. Both the Wibject and Wobject 
class inherit from visvis.BaseObject.
<table width="100%"><tr>
<td valign="top">
**Base classes:**
  * [BaseObject](#cls_BaseObject]
  * [Wibject](#cls_Wibject]
  * [Wobject](#cls_Wobject]
</td>
<td valign="top">
**Wibject classes:**
  * [Axes](#cls_Axes]
  * [AxesContainer](#cls_AxesContainer]
  * [BaseFigure](#cls_BaseFigure]
  * [BaseMapableEditor](#cls_BaseMapableEditor]
  * [BaseSlider](#cls_BaseSlider]
  * [Box](#cls_Box]
  * [ClimEditor](#cls_ClimEditor]
  * [Colorbar](#cls_Colorbar]
  * [ColormapEditor](#cls_ColormapEditor]
  * [DraggableBox](#cls_DraggableBox]
  * [Label](#cls_Label]
  * [Legend](#cls_Legend]
  * [PushButton](#cls_PushButton]
  * [RadioButton](#cls_RadioButton]
  * [RangeSlider](#cls_RangeSlider]
  * [Slider](#cls_Slider]
  * [Title](#cls_Title]
  * [ToggleButton](#cls_ToggleButton]
</td>
<td valign="top">
**Wobject classes:**
  * [BaseAxis](#cls_BaseAxis]
  * [BaseTexture](#cls_BaseTexture]
  * [Line](#cls_Line]
  * [Mesh](#cls_Mesh]
  * [MotionDataContainer](#cls_MotionDataContainer]
  * [MotionTexture2D](#cls_MotionTexture2D]
  * [MotionTexture3D](#cls_MotionTexture3D]
  * [OrientableMesh](#cls_OrientableMesh]
  * [PolarLine](#cls_PolarLine]
  * [SliceTexture](#cls_SliceTexture]
  * [SliceTextureProxy](#cls_SliceTextureProxy]
  * [Text](#cls_Text]
  * [Texture2D](#cls_Texture2D]
  * [Texture3D](#cls_Texture3D]
</td>
<td valign="top">
**Other classes:**
  * [Aarray](#cls_Aarray]
  * [BaseCamera](#cls_BaseCamera]
  * [BaseEvent](#cls_BaseEvent]
  * [BaseMesh](#cls_BaseMesh]
  * [BasePoints](#cls_BasePoints]
  * [BaseText](#cls_BaseText]
  * [EventDoubleClick](#cls_EventDoubleClick]
  * [EventEnter](#cls_EventEnter]
  * [EventKeyDown](#cls_EventKeyDown]
  * [EventKeyUp](#cls_EventKeyUp]
  * [EventLeave](#cls_EventLeave]
  * [EventMotion](#cls_EventMotion]
  * [EventMouseDown](#cls_EventMouseDown]
  * [EventMouseUp](#cls_EventMouseUp]
  * [EventPosition](#cls_EventPosition]
  * [EventScroll](#cls_EventScroll]
  * [FlyCamera](#cls_FlyCamera]
  * [KeyEvent](#cls_KeyEvent]
  * [Light](#cls_Light]
  * [MotionMixin](#cls_MotionMixin]
  * [MouseEvent](#cls_MouseEvent]
  * [OrientationForWobjects_mixClass](#cls_OrientationForWobjects_mixClass]
  * [Point](#cls_Point]
  * [Pointset](#cls_Pointset]
  * [Position](#cls_Position]
  * [Quaternion](#cls_Quaternion]
  * [Range](#cls_Range]
  * [ThreeDCamera](#cls_ThreeDCamera]
  * [Timer](#cls_Timer]
  * [Transform_Rotate](#cls_Transform_Rotate]
  * [Transform_Scale](#cls_Transform_Scale]
  * [Transform_Translate](#cls_Transform_Translate]
  * [TwoDCamera](#cls_TwoDCamera]
</td>
</tr></table>
