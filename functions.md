# The functions of Visvis 

Visvis is object oriented by nature. However, 
to facilitate creating the visualizing objects and performing other common
tasks, a set of functions is available.

Certain functions that you might be used to from Matlab 
or Matplotlib are not listed here; they are availabe as properties of the 
wibjects and wobjects (mostly the Axes and Axis objects). 

As a rule of thumb, a function
is available if it creates something (as with xlabel, title, or colorbar) 
and not if it changes a property (such as showGrid or xTicks). Of course,
there are also functions that do something that cannot be done in an 
object oriented way (such as getframe or imwrite).

The functions are defined in the visvis/functions directory. 
Anyone can make their own functions by creating a module in that 
directory that defines a function with the same name as the module.

**Here's a list of all the functions currently available:**<br/>
<table cellpadding='10px'><tr>
<td valign="top">
<a href="#aVolume">aVolume</a><br /><br /><a href="#axis">axis</a><br /><br /><a href="#bar">bar</a><br /><br /><a href="#bar3">bar3</a><br /><br /><a href="#boxplot">boxplot</a><br /><br /><a href="#callLater">callLater</a><br /><br /><a href="#cla">cla</a><br /><br /><a href="#clf">clf</a><br /><br /><a href="#close">close</a><br /><br /><a href="#closeAll">closeAll</a><br /><br /><a href="#colorbar">colorbar</a><br /><br /><a href="#draw">draw</a><br /><br /><a href="#figure">figure</a><br /><br /><a href="#gca">gca</a><br /><br /><a href="#gcf">gcf</a><br /><br /></td>
<td valign="top">
<a href="#getOpenGlInfo">getOpenGlInfo</a><br /><br /><a href="#getframe">getframe</a><br /><br /><a href="#ginput">ginput</a><br /><br /><a href="#grid">grid</a><br /><br /><a href="#help">help</a><br /><br /><a href="#hist">hist</a><br /><br /><a href="#imread">imread</a><br /><br /><a href="#imshow">imshow</a><br /><br /><a href="#imwrite">imwrite</a><br /><br /><a href="#isocontour">isocontour</a><br /><br /><a href="#isosurface">isosurface</a><br /><br /><a href="#kde">kde</a><br /><br /><a href="#legend">legend</a><br /><br /><a href="#mesh">mesh</a><br /><br /><a href="#meshRead">meshRead</a><br /><br /></td>
<td valign="top">
<a href="#meshWrite">meshWrite</a><br /><br /><a href="#movieRead">movieRead</a><br /><br /><a href="#movieShow">movieShow</a><br /><br /><a href="#movieWrite">movieWrite</a><br /><br /><a href="#peaks">peaks</a><br /><br /><a href="#plot">plot</a><br /><br /><a href="#polarplot">polarplot</a><br /><br /><a href="#processEvents">processEvents</a><br /><br /><a href="#record">record</a><br /><br /><a href="#reportIssue">reportIssue</a><br /><br /><a href="#screenshot">screenshot</a><br /><br /><a href="#solidBox">solidBox</a><br /><br /><a href="#solidCone">solidCone</a><br /><br /><a href="#solidCylinder">solidCylinder</a><br /><br /><a href="#solidLine">solidLine</a><br /><br /></td>
<td valign="top">
<a href="#solidRing">solidRing</a><br /><br /><a href="#solidSphere">solidSphere</a><br /><br /><a href="#solidTeapot">solidTeapot</a><br /><br /><a href="#subplot">subplot</a><br /><br /><a href="#surf">surf</a><br /><br /><a href="#title">title</a><br /><br /><a href="#use">use</a><br /><br /><a href="#view">view</a><br /><br /><a href="#volread">volread</a><br /><br /><a href="#volshow">volshow</a><br /><br /><a href="#volshow2">volshow2</a><br /><br /><a href="#volshow3">volshow3</a><br /><br /><a href="#xlabel">xlabel</a><br /><br /><a href="#ylabel">ylabel</a><br /><br /><a href="#zlabel">zlabel</a><br /><br /></td>
</tr></table>

----

<a name="aVolume"></a>

## [<code>aVolume(N=5, size=64)</code>](#aVolume)

  Creates a volume (3D image) with random bars. The returned numpy array has values between 0 and 1. Intended for quick illustration and test purposes.
  
  <b><u>Parameters</u></b><br /><br /><u>N : int</u><br /> The number of bars for each dimension.<br /><u>size : int</u><br /> The size of the volume (for each dimension).
  
  
  

<a name="axis"></a>

## [<code>axis(command, axes=None)</code>](#axis)

  Convenience function to set axis properties. Note that all functionality can also be applied via the properties of the Axis object.
  
  <b><u>Parameters</u></b><br /><br /><u>command : string</u><br /> The setting command to apply. See below.<br /><u>axes : Axes instance</u><br /> The axes to apply the setting to. Uses the current axes by default.
  
  <b><u>Possible string commands</u></b><br />
    * off: hide the axis (Axes.axis.visible = False)
    * on: show the axis (Axes.axis.visible = True)
    * equal: make a circle be displayed circular (Axes.daspectAuto = False)
    * auto: change the range for each dimension indepdently (Axes.daspectAuto = True)
    * tight: show all data (Axes.SetLimits())
    * ij: flip the y-axis (make second element of Axes.daspect negative)
    * xy: (make all elements of Axes.daspect positive) If you want to set an Axes' limits, use Axes.SetLimits(xlim, ylim, zlim).
  
  
  

<a name="bar"></a>

## [<code>bar(*args, width=0.75, axesAdjust=True, axes=None, **kwargs)</code>](#bar)

  Create a bar chart and returns a Bars2D instance that can be used to change the appearance of the bars (such as color).
  
  <b><u>Usage</u></b><br />
    * bar(H, ...) creates bars of specified height.
    * bar(X, H, ...) also supply their x-coordinates
  
  <b><u>Keyword arguments</u></b><br /><br /><u>width : scalar</u><br /> The width of the bars.<br /><u>color : {3-element tuple, color-char}</u><br /> The color of the bars<br /><u>colors : {3-element tuple, color-char}</u><br /> A color value for each bar.<br /><u>lc : {3-element tuple, color-char}</u><br /> The color for the bar lines (i.e. edges).<br /><u>lw : scalar</u><br /> The width of the bar lines (i.e. edges).<br /><u>axesAdjust : bool</u><br /> If True, this function will call axes.SetLimits(), and set the camera type to 3D. If daspectAuto has not been set yet, it is set to False.<br /><u>axes : Axes instance</u><br /> Display the bars in the given axes, or the current axes if not given.
  
  
  

<a name="bar3"></a>

## [<code>bar3(*args, width=0.75, axesAdjust=True, axes=None)</code>](#bar3)

  Create a 3D bar chart and returns a Bars3D instance that can be used to change the appearance of the bars (such as lighting properties and color).
  
  <b><u>Usage</u></b><br />
    * bar3(H, ...) creates bars of specified height.
    * bar3(X, H, ...) also supply their x-coordinates
    * bar3(X, Y, H, ...) supply both x- and y-coordinates
  
  <b><u>Keyword arguments</u></b><br /><br /><u>width : scalar</u><br /> The width of the bars.<br /><u>axesAdjust : bool</u><br /> If True, this function will call axes.SetLimits(), and set the camera type to 3D. If daspectAuto has not been set yet, it is set to False.<br /><u>axes : Axes instance</u><br /> Display the bars in the given axes, or the current axes if not given.
  
  
  

<a name="boxplot"></a>

## [<code>boxplot(*args, width=0.75, whiskers=1.5, axesAdjust=True, axes=None)</code>](#boxplot)

  Create a box and whisker plot and returns a BoxPlot wobject that can be used to change the appearance of the boxes (such as color).
  
  If whiskers=='violin' creates a violin plot, which displays the kernel density estimate (kde) of each data.
  
  <b><u>Usage</u></b><br />
    * boxplot(data, ...) creates boxplots for the given list of data
    * boxplot(X, data, ...) also supply x-coordinates for each data
  
  <b><u>Arguments</u></b><br /><br /><u>X : iterable (optional)</u><br /> Specify x position of the boxes.<br /><u>data : list</u><br /> List of data, where each data is a sequence (something that can be passed to numpy.array()).<br /><u>width : scalar</u><br /> The width of the boxes.<br /><u>whiskers : scalar or string</u><br /> How to draw the whiskers. If a scalar is given, it defines the length of the whiskers as a function of the IQR. In this case any points lying beyond the whiskers are drawn as outliers. If 'minmax', the whiskers simply extend to the maximal data range. If 'std', the whiskers indicate the mean +/- the standard deviation. If 'violin', a violin plot is drawn, which shows the probability density function completely.<br /><u>axesAdjust : bool</u><br /> If True, this function will call axes.SetLimits(), and set the camera type to 3D. If daspectAuto has not been set yet, it is set to False.<br /><u>axes : Axes instance</u><br /> Display the bars in the given axes, or the current axes if not given.
  
  
  

<a name="callLater"></a>

## [<code>callLater(delay, callable, *args, **kwargs)</code>](#callLater)

  Call a callable after a specified delay (in seconds), with the specified arguments and keyword-arguments.
  
  <b><u>Parameters</u></b><br /><br /><u>delay : scalar</u><br /> The delay in seconds. If zero, the callable is called right after the current processing has returned to the main loop, before any other visvis events are processed.<br /><u>callable : a callable object</u><br /> The callback that is called when the delay has passed.
  
  See also vv.Event
  
  
  

<a name="cla"></a>

## [<code>cla()</code>](#cla)

  Clear the current axes.
  
  
  

<a name="clf"></a>

## [<code>clf()</code>](#clf)

  Clear current figure.
  
  
  

<a name="close"></a>

## [<code>close(fig)</code>](#close)

  Close a figure.
  
  fig can be a Figure object or an integer representing the id of the figure to close. Note that for the first case, you migh also call fig.Destroy().
  
  
  

<a name="closeAll"></a>

## [<code>closeAll()</code>](#closeAll)

  Closes all figures.
  
  
  

<a name="colorbar"></a>

## [<code>colorbar(axes=None)</code>](#colorbar)

  Attach a colorbar to the given axes (or the current axes if not given). The reference to the colorbar instance is returned. Also see the vv.ColormapEditor wibject.
  
  
  

<a name="draw"></a>

## [<code>draw(figure=None, fast=False)</code>](#draw)

  Makes the given figure (or the current figure if None) draw itself. If fast is True, some wobjects can draw itself faster at reduced quality.
  
  This function is now more or less deprecated; visvis is designed to invoke a draw whenever necessary.
  
  
  

<a name="figure"></a>

## [<code>figure(fig=None)</code>](#figure)

  Set the specified figure to be the current figure, creating it if necessary.  fig may be a Figure object, a figure number (a positive integer), or None.  Returns the specified or created figure.
  
  
  

<a name="gca"></a>

## [<code>gca()</code>](#gca)

  Get the current axes in the current figure. If there is no axes, an Axes instance is created. To make an axes current, use Axes.MakeCurrent().
  
  See also gcf(), Figure.MakeCurrent(), Figure.currentAxes
  
  
  

<a name="gcf"></a>

## [<code>gcf()</code>](#gcf)

  Get the current figure. If there is no figure yet, figure() is called to create one. To make a figure current, use Figure.MakeCurrent().
  
  See also gca()
  
  
  

<a name="getOpenGlInfo"></a>

## [<code>getOpenGlInfo()</code>](#getOpenGlInfo)

  Get information about the OpenGl version on this system. Returned is a tuple (version, vendor, renderer, extensions)
  
  A figure is created and removed to create an openGl context if this is necessary.
  
  
  

<a name="getframe"></a>

## [<code>getframe(object)</code>](#getframe)

  Get a snapshot of the current figure or axes or axesContainer. It is retured as a numpy array (color image). Also see vv.screenshot().
  
  
  

<a name="ginput"></a>

## [<code>ginput(N=0, axes=None, ms='+', **kwargs)</code>](#ginput)

  Graphical input: select N number of points with the mouse. Returns a 2D pointset.
  
  <b><u>Parameters</u></b><br /><br /><u>N : int</u><br /> The maximum number of points to capture. If N=0, will keep capturing until the user stops it. The capturing always stops when enter is pressed or the mouse is double clicked. In the latter case a final point is added.<br /><u>axes : Axes instance</u><br /> The axes to capture the points in, or the current axes if not given.<br /><u>ms : markerStyle</u><br /> The marker style to use for the points. See plot.
  
  Any other keyword arguments are passed to plot to show the selected points and the lines between them.
  
  
  

<a name="grid"></a>

## [<code>grid(*args, axesAdjust=True, axes=None)</code>](#grid)

  Create a wireframe parametric surface.
  
  <b><u>Usage</u></b><br />
    * grid(Z) - create a grid mesh using the given image with z coordinates.
    * grid(Z, C) - also supply a texture image to map.
    * grid(X, Y, Z) - give x, y and z coordinates.
    * grid(X, Y, Z, C) - also supply a texture image to map.
  
  <b><u>Parameters</u></b><br /><br /><u>Z : A MxN 2D array</u><br /><br /><u>X : A length N 1D array, or a MxN 2D array</u><br /><br /><u>Y : A length M 1D array, or a MxN 2D array</u><br /><br /><u>C : A MxN 2D array, or a AxBx3 3D array</u><br /> If 2D, C specifies a colormap index for each vertex of Z.  If 3D, C gives a RGB image to be mapped over Z.  In this case, the sizes of C and Z need not match.
  
  <b><u>Keyword arguments</u></b><br /><br /><u>axesAdjust : bool</u><br /> If True, this function will call axes.SetLimits(), and set the camera type to 3D. If daspectAuto has not been set yet, it is set to False.<br /><u>axes : Axes instance</u><br /> Display the bars in the given axes, or the current axes if not given.
  
  <b><u>Notes</u></b><br />
    * This function should not be confused with the axis grid, see the Axis.showGrid property.
    * This function is know in Matlab as mesh(), but to avoid confusion with the vv.Mesh class, it is called grid() in visvis.
  
  Also see surf() and the solid*() methods.
  
  
  

<a name="help"></a>

## [<code>help()</code>](#help)

  Open a webbrowser with the API documentation of visvis.
  
  Note that all visvis classes and functions have docstrings, so typing for example "vv.Mesh?" in IPython or IEP gives you documentation on the fly.
  
  
  

<a name="hist"></a>

## [<code>hist(a, bins=None, range=None, normed=False, weights=None)</code>](#hist)

  Make a histogram plot of the data. Uses np.histogram (new version) internally. See its docs for more information.
  
  See the kde() function for a more accurate density estimate. See the vv.StatData for more statistics on data.
  
  <b><u>Parameters</u></b><br /><br /><u>a : array_like</u><br /> The data to calculate the historgam of.<br /><u>bins : int or sequence of scalars, optional</u><br /> If `bins` is an int, it defines the number of equal-width bins in the given range. If `bins` is a sequence, it defines the bin edges, including the rightmost edge, allowing for non-uniform bin widths. If bins is not given, the best number of bins is determined automatically using the Freedman-Diaconis rule.<br /><u>range : (float, float)</u><br /> The lower and upper range of the bins. If not provided, range is simply (a.min(), a.max()). Values outside the range are ignored.<br /><u>normed : bool</u><br /> If False, the result will contain the number of samples in each bin. If True, the result is the value of the probability *density* function at the bin, normalized such that the *integral* over the range is 1. Note that the sum of the histogram values will not be equal to 1 unless bins of unity width are chosen; it is not a probability *mass* function.<br /><u>weights : array_like</u><br /> An array of weights, of the same shape as `a`. Each value in `a` only contributes its associated weight towards the bin count (instead of 1). If `normed` is True, the weights are normalized, so that the integral of the density over the range remains 1.
  
  
  

<a name="imread"></a>

## [<code>imread(filename)</code>](#imread)

  Read image from file or http, requires imageio.
  
  
  

<a name="imshow"></a>

## [<code>imshow(im, clim=None, aa=2, interpolate=False, cm=CM_GRAY, axesAdjust=True, axes=None)</code>](#imshow)

  Display a 2D image and returns the Texture2D object.
  
  If the image is an anisotropic array (vv.Aaray), the appropriate scale and translate transformations are applied.
  
  <b><u>Parameters</u></b><br /><br /><u>im : numpy array</u><br /> The image to visualize. Can be grayscale, RGB, or RGBA.<br /><u>clim : 2-element tuple</u><br /> The color limits to scale the intensities of the image. If not given, the im.min() and im.max() are used (neglecting nan and inf).<br /><u>aa : 0, 1, 2 or 3</u><br /> Anti aliasing. 0 means no anti-aliasing. The highee the number, the better quality the anti-aliasing is (Requires a GLSL compatible OpenGl implementation). Default 2.<br /><u>interpolation : bool</u><br /> Use no interpolation (i.e. nearest neighbour) or linear interpolation.<br /><u>cm : Colormap</u><br /> Set the colormap to apply in case the image is grayscale.<br /><u>axesAdjust : bool</u><br /> If axesAdjust==True, this function will call axes.SetLimits(), set the camera type to 2D, and make axes.daspect`[`1`]` negative (i.e. flip the y-axis). If daspectAuto has not been set yet, it is set to False.<br /><u>axes : Axes instance</u><br /> Display the image in this axes, or the current axes if not given.
  
  <b><u>Notes</u></b><br /><br />
  New images are positioned on z=-0.1, such that lines and points are visible over the image. This z-pos of textures already in the axes are moved backwards if new images are displayed with imshow, such that the new image is displayed over the older ones. (the changed value is `Texture2D._trafo_trans.dz`)
  
  Visvis does not use the "hold on / hold off" system. So if updating an image, better use Texture2D.Refresh() or call Axes.Clear() first.
  
  
  

<a name="imwrite"></a>

## [<code>imwrite(filename, image, format=None)</code>](#imwrite)

  Write image (numpy array) to file, requires imageio.
  
  <b><u>Parameters</u></b><br /><br /><u>filename : string</u><br /> The name of the file to store the screenshot to. If filename is None, the interpolated image is returned as a numpy array.<br /><u>image : numpy array</u><br /> The image to write.<br /><u>format : string</u><br /> The format for the image to be saved in. If not given, the format is deduced from the filename.
  
  <b><u>Notes</u></b><br />
    * For floating point images, 0 is considered black and 1 is white.
    * For integer types, 0 is considered black and 255 is white.
  
  
  

<a name="isocontour"></a>

## [<code>isocontour(im, isovalue=None)</code>](#isocontour)

  Uses scikit-image to calculate the iso contours for the given 2D image. If isovalue is not given or None, a value between the min and max of the image is used.
  
  Returns a pointset in which each two subsequent points form a line piece. This van be best visualized using "vv.plot(result, ls='+')".
  
  
  

<a name="isosurface"></a>

## [<code>isosurface(vol, isovalue=None, step=1, useClassic=False, useValues=False)</code>](#isosurface)

  Uses scikit-image to calculate the isosurface for the given 3D image. Returns a vv.BaseMesh object.
  
  <b><u>Parameters</u></b><br /><br /><u>vol : 3D numpy array</u><br /> The volume for which to calculate the isosurface.<br /><u>isovalue : float</u><br /> The value at which the surface should be created. If not given or None, the average of the min and max of vol is used.<br /><u>step : int</u><br /> The stepsize for stepping through the volume. Larger steps yield faster but coarser results. The result shall always be topologically correct though.<br /><u>useClassic : bool</u><br /> If True, uses the classic marching cubes by Lorensen (1987) is used. This algorithm has many ambiguities and is not guaranteed to produce a topologically correct result.<br /><u>useValues : bool</u><br /> If True, the returned BaseMesh object will also have a value for each vertex, which is related to the maximum value in a local region near the isosurface.
  
  
  

<a name="kde"></a>

## [<code>kde(a, bins=None, range=None, **kwargs)</code>](#kde)

  Make a kernerl density estimate plot of the data. This is like a histogram, but produces a smoother result, thereby better represening the probability density function.
  
  See the vv.StatData for more statistics on data.
  
  <b><u>Parameters</u></b><br /><br /><u>a : array_like</u><br /> The data to calculate the historgam of.<br /><u>bins : int (optional)</u><br /> The number of bins. If not given, the best number of bins is determined automatically using the Freedman-Diaconis rule.<br /><u>kernel : float or sequence (optional)</u><br /> The kernel to use for distributing the values. If a scalar is given, a Gaussian kernel with a sigma equal to the given number is used. If not given, the best kernel is chosen baded on the number of bins.<br /><u>kwargs : keyword arguments</u><br /> These are given to the plot function.
  
  
  

<a name="legend"></a>

## [<code>legend('name1', 'name2', 'name3', ..., axes=None)</code>](#legend)

  Can also be called with a single argument being a tuple/list of strings.
  
  Set the string labels for the legend. If no string labels are given, the legend wibject is hidden again.
  
  See also the Axes.legend property.
  
  
  

<a name="mesh"></a>

## [<code>mesh(vertices, faces=None, normals=None, values=None, verticesPerFace=3, colormap=None, clim=None, texture=None, axesAdjust=True, axes=None)</code>](#mesh)

  Display a mesh of polygons, either triangles or quads.
  
  <b><u>Parameters</u></b><br /><br /><u>vertices : Nx3 array</u><br /> The positions of the vertices in 3D space.<br /><u>faces : array or list of indices</u><br /> The faces given in terms of the vertex indices.  Should be 1D, in which case the indices are grouped into groups of verticesPerFace, or Mx3 or Mx4, in which case verticesPerFace is ignored. The front of the face is defined using the right-hand-rule.<br /><u>normals : Nx3</u><br /> A list of vectors specifying the vertex normals.<br /><u>values : N, Nx2, Nx3, or Nx4 array</u><br /> Sets the color of each vertex, using values from a colormap (1D), colors from a texture (Nx2), RGB values (Nx3), or RGBA value (Nx4).<br /><u>verticesPerFace : 3 or 4</u><br /> Whether the faces are triangle or quads, if not specified in faces.<br /><u>colormap : a Colormap</u><br /> If values is 1D, the vertex colors are set from this colormap.<br /><u>clim : 2 element array</u><br /> If values is 1D, sets the values to be mapped to the limits of the colormap.  If None, the min and max of values are used.<br /><u>texture : a Texture</u><br /> If values is Nx2, the vertex colors are set from this texture.<br /><u>axesAdjust : bool</u><br /> Whether to adjust the view after the mesh is drawn.<br /><u>axes : Axes instance</u><br /> The axes into which the mesh will be added.  If None, the current axes will be used.
  
  
  

<a name="meshRead"></a>

## [<code>meshRead(fname, check=False)</code>](#meshRead)

  <b><u>Parameters</u></b><br /><br /><u>fname : string</u><br /> The name of the file to read.<br /><u>check : bool</u><br /> For the STL format: if check is True and the file is in ascii, some checks to the integrity of the file are done (which is a bit slower).
  
  <b><u>Notes on formats</u></b><br />
    * The STL format (.stl) is rather limited in the definition of the faces; smooth shading is not possible on an STL mesh.
    * The Wavefront format (.obj) is widely available.
    * For the wavefront format, material, nurbs and other fancy stuff is ignored.
    * The SSDF format (.ssdf or .bsdf) is the most efficient in terms of memory and speed, but is not widely available.
  
  
  

<a name="meshWrite"></a>

## [<code>meshWrite(fname, mesh, name='', bin=True)</code>](#meshWrite)

  <b><u>Parameters</u></b><br /><br /><u>fname : string</u><br /> The filename to write to. The extension should be one of the following: .obj .stl .ssdf .bsdf<br /><u>mesh : vv.BaseMesh</u><br /> The mesh instance to write.<br /><u>name : string (optional)</u><br /> The name of the object (e.g. 'teapot')<br /><u>bin : bool</u><br /> For the STL format: whether to write binary, which is much more compact then ascii.
  
  <b><u>Notes on formats</u></b><br />
    * The STL format (.stl) is rather limited in the definition of the faces; smooth shading is not possible on an STL mesh.
    * The Wavefront format (.obj) is widely available.
    * The SSDF format (.ssdf or .bsdf) is the most efficient in terms of memory and speed, but is not widely available.
  
  
  

<a name="movieRead"></a>

## [<code>movieRead()</code>](#movieRead)

  Proxy for imageio.mimread()
  

<a name="movieShow"></a>

## [<code>movieShow(images, duration=0.1)</code>](#movieShow)

  Show the images in the given list as a movie.
  
  <b><u>Parameters</u></b><br /><br /><u>images : list</u><br /> The 2D images (can be color images) that the movie consists of.<br /><u>clim : (min, max)</u><br /> The color limits to apply. See imshow.<br /><u>duration : scalar</u><br /> The duration (in seconds) of each frame. The real duration can differ from the given duration, depending on the performance of your system.<br /><u>axesAdjust : bool</u><br /> If axesAdjust==True, this function will call axes.SetLimits(), set the camera type to 2D, and make axes.daspect`[`1`]` negative (i.e. flip the y-axis). If daspectAuto has not been set yet, it is set to False.<br /><u>axes : Axes instance</u><br /> Display the image in this axes, or the current axes if not given.
  
  
  

<a name="movieWrite"></a>

## [<code>movieWrite()</code>](#movieWrite)

  Proxy for imageio.mimwrite()
  

<a name="peaks"></a>

## [<code>peaks()</code>](#peaks)

  Returs a 2D map of z-values that represent an example landscape with Gaussian blobs.
  
  
  

<a name="plot"></a>

## [<code>plot(*args, lw=1, lc='b', ls="-", mw=7, mc='b', ms='', mew=1, mec='k', alpha=1, axesAdjust=True, axes=None)</code>](#plot)

  Plot 1, 2 or 3 dimensional data and return the Line object.
  
  <b><u>Usage</u></b><br />
    * plot(Y, ...) plots a 1D signal, with the values plotted along the y-axis
    * plot(X, Y, ...) also supplies x coordinates
    * plot(X, Y, Z, ...) also supplies z coordinates
    * plot(P, ...) plots using a Point or Pointset instance
  
  <b><u>Keyword arguments</u></b><br /><br />
  (The longer names for the line properties can also be used)<br /><u>lw : scalar</u><br /> lineWidth. The width of the line. If zero, no line is drawn.<br /><u>mw : scalar</u><br /> markerWidth. The width of the marker. If zero, no marker is drawn.<br /><u>mew : scalar</u><br /> markerEdgeWidth. The width of the edge of the marker.<br /><u>lc : 3-element tuple or char</u><br /> lineColor. The color of the line. A tuple should represent the RGB values between 0 and 1. If a char is given it must be one of 'rgbmcywk', for reg, green, blue, magenta, cyan, yellow, white, black, respectively.<br /><u>mc : 3-element tuple or char</u><br /> markerColor. The color of the marker. See lineColor.<br /><u>mec : 3-element tuple or char</u><br /> markerEdgeColor. The color of the edge of the marker.<br /><u>ls : string</u><br /> lineStyle. The style of the line. (See below)<br /><u>ms : string</u><br /> markerStyle. The style of the marker. (See below)<br /><u>axesAdjust : bool</u><br /> If axesAdjust==True, this function will call axes.SetLimits(), set the camera type to 2D when plotting 2D data and to 3D when plotting 3D data. If daspectAuto has not been set yet, it is set to True.<br /><u>axes : Axes instance</u><br /> Display the image in this axes, or the current axes if not given.
  
  <b><u>Line styles</u></b><br />
    * Solid line: '-'
    * Dotted line: ':'
    * Dashed line: '--'
    * Dash-dot line: '-.' or '.-'
    * A line that is drawn between each pair of points: '+'
    * No line: '' or None.
  
  <b><u>Marker styles</u></b><br />
    * Plus: '+'
    * Cross: 'x'
    * Square: 's'
    * Diamond: 'd'
    * Triangle (pointing up, down, left, right): '^', 'v', '<', '>'
    * Pentagram star: 'p' or '*'
    * Hexgram: 'h'
    * Point/cirle: 'o' or '.'
    * No marker: '' or None
  
  
  

<a name="polarplot"></a>

## [<code>polarplot(*args, inRadians=False, lw=1, lc='b', ls="-", mw=7, mc='b', ms='', mew=1, mec='k', alpha=1, axesAdjust=True, axes=None)</code>](#polarplot)

  Plot 2D polar data, using a polar axis to draw a polar grid.
  
  <b><u>Usage</u></b><br />
    * plot(Y, ...) plots a 1D polar signal.
    * plot(X, Y, ...) also supplies angular coordinates
    * plot(P, ...) plots using a Point or Pointset instance
  
  <b><u>Keyword arguments</u></b><br /><br />
  (The longer names for the line properties can also be used)<br /><u>lw : scalar</u><br /> lineWidth. The width of the line. If zero, no line is drawn.<br /><u>mw : scalar</u><br /> markerWidth. The width of the marker. If zero, no marker is drawn.<br /><u>mew : scalar</u><br /> markerEdgeWidth. The width of the edge of the marker.<br /><u>lc : 3-element tuple or char</u><br /> lineColor. The color of the line. A tuple should represent the RGB values between 0 and 1. If a char is given it must be one of 'rgbmcywk', for reg, green, blue, magenta, cyan, yellow, white, black, respectively.<br /><u>mc : 3-element tuple or char</u><br /> markerColor. The color of the marker. See lineColor.<br /><u>mec : 3-element tuple or char</u><br /> markerEdgeColor. The color of the edge of the marker.<br /><u>ls : string</u><br /> lineStyle. The style of the line. (See below)<br /><u>ms : string</u><br /> markerStyle. The style of the marker. (See below)<br /><u>axesAdjust : bool</u><br /> If axesAdjust==True, this function will call axes.SetLimits(), and set the camera type to 2D.<br /><u>axes : Axes instance</u><br /> Display the image in this axes, or the current axes if not given.
  
  <b><u>Line styles</u></b><br />
    * Solid line: '-'
    * Dotted line: ':'
    * Dashed line: '--'
    * Dash-dot line: '-.' or '.-'
    * A line that is drawn between each pair of points: '+'
    * No line: '' or None.
  
  <b><u>Marker styles</u></b><br />
    * Plus: '+'
    * Cross: 'x'
    * Square: 's'
    * Diamond: 'd'
    * Triangle (pointing up, down, left, right): '^', 'v', '<', '>'
    * Pentagram star: 'p' or '*'
    * Hexgram: 'h'
    * Point/cirle: 'o' or '.'
    * No marker: '' or None
  
  <b><u>Polar axis</u></b><br /><br />
  This polar axis has a few specialized methods for adjusting the polar plot. Access these via vv.gca().axis.
    * SetLimits(thetaRange, radialRange)
    * thetaRange, radialRange = GetLimits()
    * angularRefPos: Get and Set methods for the relative screen angle of the 0 degree polar reference.  Default is 0 degs which corresponds to the positive x-axis (y =0)
    * isCW: Get and Set methods for the sense of rotation CCW or CW. This method takes/returns a bool (True if the default CW).
  
  <b><u>Interaction</u></b><br />
    * Drag mouse up/down to translate radial axis.
    * Drag mouse left/right to rotate angular ref position.
    * Drag mouse + shift key up/down to rescale radial axis (min R fixed).
  
  
  

<a name="processEvents"></a>

## [<code>processEvents()</code>](#processEvents)

  Processes all GUI events (and thereby all visvis events). Users can periodically call this function during running an algorithm to keep the figures responsove.
  
  Note that IEP and IPython can integrate the GUI event loop to periodically update the GUI events when idle.
  
  Also see Figure.DrawNow()
  
  
  

<a name="record"></a>

## [<code>record(object)</code>](#record)

  Take a snapshot of the given figure or axes after each draw. A Recorder instance is returned, with which the recording can be stopped, continued, and exported to GIF, SWF or AVI.
  

<a name="reportIssue"></a>

## [<code>reportIssue()</code>](#reportIssue)

  help()
  
  Open a webbrowser with the visvis website at the issue list.
  
  
  
  
  

<a name="screenshot"></a>

## [<code>screenshot(filename, ob=None sf=2, bg=None, format=None)</code>](#screenshot)

  Make a screenshot and store it to a file, using cubic interpolation to increase the resolution (and quality) of the image.
  
  <b><u>Parameters</u></b><br /><br /><u>filename : string</u><br /> The name of the file to store the screenshot to. If filename is None, the interpolated image is returned as a numpy array.<br /><u>ob : Axes, AxesContainer, or Figure</u><br /> The object to take the screenshot of. The AxesContainer can be obtained using vv.gca().parent. It can be usefull to take a screeshot of an axes including thickmarks and labels.<br /><u>sf : integer</u><br /> The scale factor. The image is increased in size with this factor, using a high quality interpolation method. A factor of 2 or 3 is recommended; the image quality does not improve with higher factors. If using a sf larger than 1, the image is best saved in the jpg format.<br /><u>bg : 3-element tuple or char</u><br /> The color of the background. If bg is given, ob.bgcolor is set to bg before the frame is captured.<br /><u>format : string</u><br /> The format for the screenshot to be saved in. If not given, the format is deduced from the filename.
  
  <b><u>Notes</u></b><br /><br />
  Uses vv.getframe(ob) to obtain the image in the figure or axes. That image is interpolated with the given scale factor (sf) using bicubic interpolation. Then  vv.imwrite(filename, ..) is used to store the resulting image to a file.
  
  <b><u>Rationale</u></b><br /><br />
  We'd prefer storing screenshots of plots as vector (eps) images, but the nature of OpenGl prevents this. By applying high quality interpolation (using a cardinal spline), the resolution can be increased, thereby significantly improving the visibility/smoothness for lines and fonts. Use this to produce publication quality snapshots of your plots.
  
  
  

<a name="solidBox"></a>

## [<code>solidBox(translation=None, scaling=None, direction=None, rotation=None, axesAdjust=True, axes=None)</code>](#solidBox)

  Creates a solid cube (or box if you scale it) centered at the origin. Returns an OrientableMesh.
  
  <b><u>Parameters</u></b><br /><br />
  Note that translation, scaling, and direction can also be given using a Point instance.<br /><u>translation : (dx, dy, dz), optional</u><br /> The translation in world units of the created world object. scaling: (sx, sy, sz), optional The scaling in world units of the created world object. direction: (nx, ny, nz), optional Normal vector that indicates the direction of the created world object. rotation: scalar, optional The anle (in degrees) to rotate the created world object around its direction vector.<br /><u>axesAdjust : bool</u><br /> If True, this function will call axes.SetLimits(), and set the camera type to 3D. If daspectAuto has not been set yet, it is set to False.<br /><u>axes : Axes instance</u><br /> Display the bars in the given axes, or the current axes if not given.
  
  
  

<a name="solidCone"></a>

## [<code>solidCone(translation=None, scaling=None, direction=None, rotation=None, N=16, M=16, axesAdjust=True, axes=None)</code>](#solidCone)

  Creates a solid cone with quad faces and its base at the origin. Returns an OrientableMesh instance.
  
  <b><u>Parameters</u></b><br /><br />
  Note that translation, scaling, and direction can also be given using a Point instance.<br /><u>translation : (dx, dy, dz), optional</u><br /> The translation in world units of the created world object. scaling: (sx, sy, sz), optional The scaling in world units of the created world object. direction: (nx, ny, nz), optional Normal vector that indicates the direction of the created world object. rotation: scalar, optional The anle (in degrees) to rotate the created world object around its direction vector.<br /><u>N : int</u><br /> The number of subdivisions around its axis. If smaller than 8, flat shading is used instead of smooth shading. With N=4, a pyramid is obtained.<br /><u>M : int</u><br /> The number of subdivisions along its axis. If smaller than 8, flat shading is used instead of smooth shading.<br /><u>axesAdjust : bool</u><br /> If True, this function will call axes.SetLimits(), and set the camera type to 3D. If daspectAuto has not been set yet, it is set to False.<br /><u>axes : Axes instance</u><br /> Display the bars in the given axes, or the current axes if not given.
  
  
  

<a name="solidCylinder"></a>

## [<code>solidCylinder( translation=None, scaling=None, direction=None, rotation=None, N=16, M=16, axesAdjust=True, axes=None)</code>](#solidCylinder)

  Creates a cylinder object with quad faces and its base at the origin. Returns an OrientableMesh instance.
  
  <b><u>Parameters</u></b><br /><br />
  Note that translation, scaling, and direction can also be given using a Point instance.<br /><u>translation : (dx, dy, dz), optional</u><br /> The translation in world units of the created world object. scaling: (sx, sy, sz), optional The scaling in world units of the created world object. direction: (nx, ny, nz), optional Normal vector that indicates the direction of the created world object. rotation: scalar, optional The anle (in degrees) to rotate the created world object around its direction vector.<br /><u>N : int</u><br /> The number of subdivisions around its axis. If smaller than 8, flat shading is used instead of smooth shading.<br /><u>M : int</u><br /> The number of subdivisions along its axis. If smaller than 8, flat shading is used instead of smooth shading.<br /><u>axesAdjust : bool</u><br /> If True, this function will call axes.SetLimits(), and set the camera type to 3D. If daspectAuto has not been set yet, it is set to False.<br /><u>axes : Axes instance</u><br /> Display the bars in the given axes, or the current axes if not given.
  
  
  

<a name="solidLine"></a>

## [<code>solidLine(pp, radius=1.0, N=16, axesAdjust=True, axes=None)</code>](#solidLine)

  Creates a solid line in 3D space.
  
  <b><u>Parameters</u></b><br /><br />
  Note that translation, scaling, and direction can also be given using a Point instance.<br /><u>pp : Pointset</u><br /> The sequence of points of which the line consists.<br /><u>radius : scalar or sequence</u><br /> The radius of the line to create. If a sequence if given, it specifies the radius for each point in pp.<br /><u>N : int</u><br /> The number of subdivisions around its centerline. If smaller than 8, flat shading is used instead of smooth shading.<br /><u>axesAdjust : bool</u><br /> If True, this function will call axes.SetLimits(), and set the camera type to 3D. If daspectAuto has not been set yet, it is set to False.<br /><u>axes : Axes instance</u><br /> Display the bars in the given axes, or the current axes if not given.
  
  
  

<a name="solidRing"></a>

## [<code>solidRing(translation=None, scaling=None, direction=None, rotation=None, thickness=0.25, N=16, M=16, axesAdjust=True, axes=None)</code>](#solidRing)

  Creates a solid ring with quad faces oriented at the origin. Returns an OrientableMesh instance.
  
  <b><u>Parameters</u></b><br /><br />
  Note that translation, scaling, and direction can also be given using a Point instance.<br /><u>translation : (dx, dy, dz), optional</u><br /> The translation in world units of the created world object. scaling: (sx, sy, sz), optional The scaling in world units of the created world object. direction: (nx, ny, nz), optional Normal vector that indicates the direction of the created world object. rotation: scalar, optional The anle (in degrees) to rotate the created world object around its direction vector.<br /><u>thickness : scalar</u><br /> The tickness of the ring, represented as a fraction of the radius.<br /><u>N : int</u><br /> The number of subdivisions around its axis. If smaller than 8, flat shading is used instead of smooth shading.<br /><u>M : int</u><br /> The number of subdivisions along its axis. If smaller than 8, flat shading is used instead of smooth shading.<br /><u>axesAdjust : bool</u><br /> If True, this function will call axes.SetLimits(), and set the camera type to 3D. If daspectAuto has not been set yet, it is set to False.<br /><u>axes : Axes instance</u><br /> Display the bars in the given axes, or the current axes if not given.
  
  
  

<a name="solidSphere"></a>

## [<code>solidSphere(translation=None, scaling=None, direction=None, rotation=None, N=16, M=16, axesAdjust=True, axes=None)</code>](#solidSphere)

  Creates a solid sphere with quad faces and centered at the origin. Returns an OrientableMesh instance.
  
  <b><u>Parameters</u></b><br /><br />
  Note that translation, scaling, and direction can also be given using a Point instance.<br /><u>translation : (dx, dy, dz), optional</u><br /> The translation in world units of the created world object. scaling: (sx, sy, sz), optional The scaling in world units of the created world object. direction: (nx, ny, nz), optional Normal vector that indicates the direction of the created world object. rotation: scalar, optional The anle (in degrees) to rotate the created world object around its direction vector.<br /><u>N : int</u><br /> The number of subdivisions around the Z axis (similar to lines of longitude). If smaller than 8, flat shading is used instead of smooth shading.<br /><u>M : int</u><br /> The number of subdivisions along the Z axis (similar to lines of latitude). If smaller than 8, flat shading is used instead of smooth shading.<br /><u>axesAdjust : bool</u><br /> If True, this function will call axes.SetLimits(), and set the camera type to 3D. If daspectAuto has not been set yet, it is set to False.<br /><u>axes : Axes instance</u><br /> Display the bars in the given axes, or the current axes if not given.
  
  
  

<a name="solidTeapot"></a>

## [<code>solidTeapot( translation=None, scaling=None, direction=None, rotation=None, axesAdjust=True, axes=None)</code>](#solidTeapot)

  Create a model of a teapot (a teapotahedron) with its bottom at the origin. Returns an OrientableMesh instance.
  
  <b><u>Parameters</u></b><br /><br />
  Note that translation, scaling, and direction can also be given using a Point instance.<br /><u>translation : (dx, dy, dz), optional</u><br /> The translation in world units of the created world object. scaling: (sx, sy, sz), optional The scaling in world units of the created world object. direction: (nx, ny, nz), optional Normal vector that indicates the direction of the created world object. rotation: scalar, optional The anle (in degrees) to rotate the created world object around its direction vector.<br /><u>axesAdjust : bool</u><br /> If True, this function will call axes.SetLimits(), and set the camera type to 3D. If daspectAuto has not been set yet, it is set to False.<br /><u>axes : Axes instance</u><br /> Display the bars in the given axes, or the current axes if not given.
  
  
  

<a name="subplot"></a>

## [<code>subplot(ncols, nrows, nr)</code>](#subplot)

  Create or return axes in current figure. Note that subplot(322) is the same as subplot(3,2,2).
  
  <b><u>Parameters</u></b><br /><br /><u>ncols : int</u><br /> The number of columns to devide the figure in.<br /><u>nrows : int</u><br /> The number of rows to devide the figure in.<br /><u>nr : int</u><br /> The subfigure number on the grid specified by ncols and nrows. Should be at least one. subplot(221) is the top left. subplot(222) is the top right.
  
  <b><u>Notes</u></b><br /><br />
  It is checked whether (the center of) an axes is present at the specified grid location. If so, that axes is returned. Otherwise a new axes is created at that location.
  
  
  

<a name="surf"></a>

## [<code>surf(..., axesAdjust=True, axes=None)</code>](#surf)

  Shaded surface plot.
  
  <b><u>Usage</u></b><br />
    * surf(Z) - create a surface using the given image with z coordinates.
    * surf(Z, C) - also supply a texture image to map.
    * surf(X, Y, Z) - give x, y and z coordinates.
    * surf(X, Y, Z, C) - also supply a texture image to map.
  
  <b><u>Parameters</u></b><br /><br /><u>Z : A MxN 2D array</u><br /><br /><u>X : A length N 1D array, or a MxN 2D array</u><br /><br /><u>Y : A length M 1D array, or a MxN 2D array</u><br /><br /><u>C : A MxN 2D array, or a AxBx3 3D array</u><br /> If 2D, C specifies a colormap index for each vertex of Z.  If 3D, C gives a RGB image to be mapped over Z.  In this case, the sizes of C and Z need not match.
  
  <b><u>Keyword arguments</u></b><br /><br /><u>axesAdjust : bool</u><br /> If axesAdjust==True, this function will call axes.SetLimits(), and set the camera type to 3D. If daspectAuto has not been set yet, it is set to False.<br /><u>axes : Axes instance</u><br /> Display the image in this axes, or the current axes if not given.
  
  Also see grid()
  
  
  

<a name="title"></a>

## [<code>title(text, axes=None)</code>](#title)

  Show title above axes. Remove title by suplying an empty string.
  
  <b><u>Parameters</u></b><br /><br /><u>text : string</u><br /> The text to display.<br /><u>axes : Axes instance</u><br /> Display the image in this axes, or the current axes if not given.
  
  
  

<a name="use"></a>

## [<code>use(backendName=None)</code>](#use)

  Use the specified backend and return an App instance that has a Run() method to enter the GUI toolkit's mainloop, and a ProcessEvents() method to process any GUI events.
  
  This function is only required to explicitly choose a specific backend, or to obtain the application object; when this function is not used, vv.figure() will select a backend automatically.
  
  <b><u>Backend selection</u></b><br /><br />
  If no backend is given, returns the previously selected backend. If no backend was yet selected, a suitable backend is selected automatically. This is done by detecting whether any of the backend toolkits is already loaded. If not, visvis tries to load the vv.settings.preferredBackend first.
  
  Note: the backend can be changed even when figures are created with another backend, but this is not recommended.
  
  <b><u>Example embedding in Qt4</u></b><br />
  {{{
  # Near the end of the script:
  
  # Get app instance and create native app
  app = vv.use('pyside')
  app.Create()
  
  # Create window
  m = MainWindow()
  m.resize(560, 420)
  m.show()
  
  # Run main loop
  app.Run()
  
  }}}

<a name="view"></a>

## [<code>view(viewparams=None, axes=None, **kw)</code>](#view)

  Get or set the view parameters for the given axes.
  
  <b><u>Parameters</u></b><br /><br /><u>viewparams : dict</u><br /> View parameters to set.<br /><u>axes : Axes instance</u><br /> The axes the view parameters are for.  Uses the current axes by default. keyword pairs View parameters to set.  These take precidence.
  
  If neither viewparams or any keyword pairs are given, returns the current view parameters (as a dict).  Otherwise, sets the view parameters given.
  

<a name="volread"></a>

## [<code>volread(filename)</code>](#volread)

  Read volume from a file. If filename is 'stent', read a dedicated test dataset. For reading any other kind of volume, the imageio package is required.
  
  
  

<a name="volshow"></a>

## [<code>volshow(vol, clim=None, cm=CM_GRAY, axesAdjust=True, axes=None)</code>](#volshow)

  Display a 3D image (a volume).
  
  This is a convenience function that calls either volshow3() or volshow2(). If the current system supports it (OpenGL version >= 2.0), displays a 3D  rendering (volshow3). Otherwise shows three slices that can be moved interactively (volshow2).
  
  <b><u>Parameters</u></b><br /><br /><u>vol : numpy array</u><br /> The 3D image to visualize. Can be grayscale, RGB, or RGBA. If the volume is an anisotropic array (vv.Aaray), the appropriate scale and translate transformations are applied.<br /><u>clim : 2-element tuple</u><br /> The color limits to scale the intensities of the image. If not given, the im.min() and im.max() are used (neglecting nan and inf).<br /><u>cm : Colormap</u><br /> Set the colormap to apply in case the volume is grayscale.<br /><u>axesAdjust : bool</u><br /> If axesAdjust==True, this function will call axes.SetLimits(), and set the camera type to 3D. If daspectAuto has not been set yet, it is set to False.<br /><u>axes : Axes instance</u><br /> Display the image in this axes, or the current axes if not given.
  
  Any other keyword arguments are passed to either volshow2() or volshow3().
  
  
  

<a name="volshow2"></a>

## [<code>volshow2(vol, clim=None, renderStyle=None, cm=CM_GRAY, axesAdjust=True, axes=None)</code>](#volshow2)

  Display a 3D image (a volume) using three slice textures that can be moved interactively. Returns a SliceTextureProxy instance that "wraps" the three SliceTexture instances.
  
  <b><u>Parameters</u></b><br /><br /><u>vol : numpy array</u><br /> The 3D image to visualize. Can be grayscale, RGB, or RGBA. If the volume is an anisotropic array (vv.Aaray), the appropriate scale and translate transformations are applied.<br /><u>clim : 2-element tuple</u><br /> The color limits to scale the intensities of the image. If not given, the im.min() and im.max() are used (neglecting nan and inf).<br /><u>renderStyle : not used</u><br /> This parameter is included for compatibility with volshow3. Its value is ignored.<br /><u>cm : Colormap</u><br /> Set the colormap to apply in case the volume is grayscale.<br /><u>axesAdjust : bool</u><br /> If axesAdjust==True, this function will call axes.SetLimits(), and set the camera type to 3D. If daspectAuto has not been set yet, it is set to False.<br /><u>axes : Axes instance</u><br /> Display the image in this axes, or the current axes if not given.
  
  
  

<a name="volshow3"></a>

## [<code>volshow3(vol, clim=None, renderStyle='mip', cm=CM_GRAY, axesAdjust=True, axes=None)</code>](#volshow3)

  Display a 3D image (a volume) using volume rendering, and returns the Texture3D object.
  
  <b><u>Parameters</u></b><br /><br /><u>vol : numpy array</u><br /> The 3D image to visualize. Can be grayscale, RGB, or RGBA. If the volume is an anisotropic array (vv.Aaray), the appropriate scale and translate transformations are applied.<br /><u>clim : 2-element tuple</u><br /> The color limits to scale the intensities of the image. If not given, the im.min() and im.max() are used (neglecting nan and inf).<br /><u>renderStyle : {'mip', 'iso', 'ray'}</u><br /> The render style to use. Maximum intensity projection (default), isosurface rendering (using lighting), raycasting.<br /><u>cm : Colormap</u><br /> Set the colormap to apply in case the volume is grayscale.<br /><u>axesAdjust : bool</u><br /> If axesAdjust==True, this function will call axes.SetLimits(), and set the camera type to 3D. If daspectAuto has not been set yet, it is set to False.<br /><u>axes : Axes instance</u><br /> Display the image in this axes, or the current axes if not given.
  
  
  

<a name="xlabel"></a>

## [<code>xlabel(text, axes=None)</code>](#xlabel)

  Set the xlabel of an axes. Note that you can also use "axes.axis.xLabel = text".
  
  <b><u>Parameters</u></b><br /><br /><u>text : string</u><br /> The text to display.<br /><u>axes : Axes instance</u><br /> Display the image in this axes, or the current axes if not given.
  
  
  

<a name="ylabel"></a>

## [<code>ylabel(text, axes=None)</code>](#ylabel)

  Set the ylabel of an axes. Note that you can also use "axes.axis.yLabel = text".
  
  <b><u>Parameters</u></b><br /><br /><u>text : string</u><br /> The text to display.<br /><u>axes : Axes instance</u><br /> Display the image in this axes, or the current axes if not given.
  
  
  

<a name="zlabel"></a>

## [<code>zlabel(text, axes=None)</code>](#zlabel)

  Set the zlabel of an axes. Note that you can also use "axes.axis.zLabel = text".
  
  <b><u>Parameters</u></b><br /><br /><u>text : string</u><br /> The text to display.<br /><u>axes : Axes instance</u><br /> Display the image in this axes, or the current axes if not given.
  
  
  

