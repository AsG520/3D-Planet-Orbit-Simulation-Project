# Ursina Import
from ursina import color, Entity, Ursina, window, EditorCamera, camera, Vec3, held_keys, load_texture, Grid, Text, mouse, Audio, ThinSlider, Tooltip, Button
# Shader Import
from ursina.shaders import lit_with_shadows_shader, unlit_shader
# TrailRenderer Import
from ursina.prefabs.trail_renderer import TrailRenderer
# Math Import
import math

# Reference/Citation: https://www.youtube.com/watch?v=w2gu9Ah95l0&list=PLgQYnHnDxgtg-I3m01mGc5wfJwqpT9S3i
# Ursina Engine
app = Ursina(title = '3D Planet Orbit Simulation')

# Reference/Citation: https://www.youtube.com/watch?v=pDTdZGxlkLo
# Window Border
window.borderless = True
# Window Exit Button
window.exit_button.enabled = True
# Window Cog Button
window.cog_button.enabled = True
# Window Cog Button Color
window.cog_button.color = color.white
# Window Entity Counter
window.entity_counter.enabled = False
# Window Collider Counter
window.collider_counter.enabled = False
# Window Dimensions
window.size = (800, 600)
# Window Background Color
window.color = color.black

# Reference/Citation: https://docs.python.org/3/tutorial/classes.html
# Planet Class
class Planet:
    # Customize Constructor
    def __init__(self, color, scale_x, scale_y, scale_z, position, texture, shader, rotation = Vec3(0, 0, 0)):
        # Color
        self.color = color 
        # Scale X
        self.scale_x = scale_x
        # Scale Y
        self.scale_y = scale_y
        # Scale Z
        self.scale_z = scale_z
        # Position (x, y, z)
        self.position = position
        # Shader
        # Reference/Citation: https://www.youtube.com/watch?v=jD7cdr6-b34&t=3s
        self.shader = shader
        # Texture
        self.texture = texture
        # Rotation
        self.rotation = rotation
           
    # Accessor
    def getPlanet(self):
        # Entity 
        self.planet = Entity(
            # Model
            model = "sphere",
            # Color
            color = self.color,
            # Position (x, y, z)
            position = self.position,
            # Shader
            shader = self.shader,
            # Texture
            texture = self.texture,
            # Rotation
            rotation = self.rotation,
            # Scale X
            scale_x = self.scale_x,
            # Scale Y
            scale_y = self.scale_y,
            # Scale Z
            scale_z = self.scale_z,
            # Collider
            collider = 'sphere'
        ) 

# Reference/Citation: https://www.ursinaengine.org/api_reference.html#Cursor
# Cursor
cursor = Entity(parent = camera.ui, model = 'quad', color = color.red, scale = 0.008, rotation_z = 45)

# Reference/Citation of Text: https://www.ursinaengine.org/api_reference.html#Text

# Reference/Citation: https://www.ursinaengine.org/api_reference.html#Audio
# Initializing Audio
a = Audio('space_sound', loop = True, autoplay = True)

# Reference/Citation: https://www.ursinaengine.org/api_reference.html#TrailRenderer
# Trail Renderer List
trail_renderers = []

# Time
t = 0

# Reference/Citation: https://www.ursinaengine.org/api_reference.html#Slider
# Slider
slider = ThinSlider(max = 100, dynamic = True, position = (-0.25, -0.45))
# Slider Text
slider.knob.text_entity.enabled = False

# Moon
moon = Planet(color.white, 1, 1, 1, (68, 0, 0), load_texture('moon.png'), unlit_shader, rotation = Vec3(0, 0, 6.68))
moon.getPlanet()

# Sun        
sun = Planet(color.white, 15, 15, 15, (0, 3, 0), load_texture('sun.png'), lit_with_shadows_shader, rotation = Vec3(0, 0, 7.25))
sun.getPlanet()

# Sun Text
sun_text = Text(text = "Sun", position = (0, 0, 0), parent = sun.planet, origin = (0, 0), color = color.white, scale = 10, billboard = True)
    
# Mercury   
mercury = Planet(color.white, 3, 3, 3, (20, 0, 0), load_texture('mercury.png'),  unlit_shader, rotation = Vec3(0, 0, 0.034))
mercury.getPlanet()

# Mercury Trail
tr_mercury = TrailRenderer(size = (mercury.planet.scale_x, mercury.planet.scale_y), segments = 50, fade_speed = 1, parent = mercury.planet, color_gradient = [color.gray, color.gray.tint(-0.5), color.clear])
trail_renderers.append(tr_mercury)

# Mercury Text
mercury_text = Text(text = "Mercury", position = (0, 1, 0), parent = mercury.planet, origin = (0, 0), color = color.white, scale = 10, billboard = True)
    
# Venus
venus = Planet(color.white, 4, 4, 4, (40, 0, 0), load_texture('venus.png'), unlit_shader,rotation = Vec3(0, 0, 177.4))
venus.getPlanet()

# Venus Trail
tr_venus = TrailRenderer(size = (venus.planet.scale_x, venus.planet.scale_y), segments = 50, fade_speed = 1, parent = venus.planet, color_gradient = [color.orange, color.orange.tint(-0.5), color.clear])
trail_renderers.append(tr_venus)

# Venus Text
venus_text = Text(text = "Venus", position = (0, 1, 0), parent = venus.planet, origin = (0, 0), color = color.white, scale = 10, billboard = True)

# Earth
earth = Planet(color.white, 5, 5, 5, (60, 0, 0), load_texture('earth.png'), unlit_shader, rotation = Vec3(0, 0, 23.4))
earth.getPlanet()

# Earth Trail
tr_earth = TrailRenderer(size = (earth.planet.scale_x, earth.planet.scale_y), segments = 50, fade_speed = 1, parent = earth.planet, color_gradient = [color.blue, color.blue.tint(-0.5), color.clear])
trail_renderers.append(tr_earth)

# Earth Text
earth_text = Text(text = "Earth", position = (0, 1, 0), parent = earth.planet, origin = (0, 0), color = color.white, scale = 10, billboard = True)

# Mars
mars = Planet(color.white, 4.5, 4.5, 4.5, (80, 0, 0), load_texture('mars.png'), unlit_shader, rotation = Vec3(0, 0, 25.19))
mars.getPlanet()

# Mars Trail
tr_mars = TrailRenderer(size = (mars.planet.scale_x, mars.planet.scale_y), segments = 50, fade_speed = 1, parent = mars.planet, color_gradient = [color.red, color.red.tint(-0.5), color.clear])
trail_renderers.append(tr_mars)

# Mars Text
mars_text = Text(text = "Mars", position = (0, 1, 0), parent = mars.planet, origin = (0, 0), color = color.white, scale = 10, billboard = True)

# Phobos (Moon of Mars)
phobos = Planet(color.white, 1.5, 1.5, 1.5, (84, 0, 0), load_texture('phobos.png'), unlit_shader, rotation = Vec3(0, 0, 0))
phobos.getPlanet()

# Deimos (Moon of Mars)
deimos = Planet(color.white, 1, 1, 1, (88, 0, 0), load_texture('deimos.png'), unlit_shader, rotation = Vec3(0, 0, 0))
deimos.getPlanet()

# Jupiter
jupiter = Planet(color.white, 8, 8, 8, (100, 0, 0), load_texture('jupiter.png'), unlit_shader, rotation = Vec3(0, 0, 3.13))
jupiter.getPlanet()

# Jupiter Trail
tr_jupiter = TrailRenderer(size = (jupiter.planet.scale_x, jupiter.planet.scale_y), segments = 50, fade_speed = 1, parent = jupiter.planet, color_gradient = [color.brown, color.brown.tint(-0.5), color.clear])
trail_renderers.append(tr_jupiter)

# Jupiter Text
jupiter_text = Text(text = "Jupiter", position = (0, 1, 0), parent = jupiter.planet, origin = (0, 0), color = color.white, scale = 10, billboard = True)

# Io (Moon of Jupiter)
io = Planet(color.white, 2, 2, 2, (100, 0, 0), load_texture('io.png'), unlit_shader, rotation = Vec3(0, 0, 3.13))
io.getPlanet()

# Europa (Moon of Jupiter)
europa = Planet(color.white, 1.8, 1.8, 1.8, (100, 0, 0), load_texture('europa.png'), unlit_shader, rotation = Vec3(0, 0, 3.13))
europa.getPlanet()

# Ganymede (Moon of Jupiter)
ganymede = Planet(color.white, 2.5, 2.5, 2.5, (100, 0, 0), load_texture('ganymede.png'), unlit_shader, rotation = Vec3(0, 0, 3.13))
ganymede.getPlanet()

# Callisto (Moon of Jupiter)
callisto = Planet(color.white, 2.3, 2.3, 2.3, (100, 0, 0), load_texture('callisto.png'), unlit_shader, rotation = Vec3(0, 0, 3.13))
callisto.getPlanet()

# Amalthea (Moon of Jupiter)
amalthea = Planet(color.white, 1, 1, 1, (100, 0, 0), load_texture('amalthea.png'), unlit_shader, rotation = Vec3(0, 0, 3.13))
amalthea.getPlanet()

# Himalia (Moon of Jupiter)
himalia = Planet(color.white, 1, 1, 1, (100, 0, 0), load_texture('himalia.png'), unlit_shader, rotation = Vec3(0, 0, 3.13))
himalia.getPlanet()

# Saturn
saturn = Planet(color.white, 7, 7 , 7, (120, 0, 0), load_texture('saturn.png'), unlit_shader, rotation = Vec3(0, 0, 26.73))
saturn.getPlanet()

# Saturn Trail
tr_saturn = TrailRenderer(size = (saturn.planet.scale_x, saturn.planet.scale_y), segments = 50, fade_speed = 1, parent = saturn.planet, color_gradient = [color.brown, color.brown.tint(-0.5), color.clear])
trail_renderers.append(tr_saturn)

# Saturn Text
saturn_text = Text(text = "Saturn", position = (0, 1, 0), parent = saturn.planet, origin = (0, 0), color = color.white, scale = 10, billboard = True)

# Titan (Moon of Saturn)
titan = Planet(color.white, 2, 2, 2, (130, 0, 0), load_texture('titan.png'), unlit_shader, rotation = Vec3(0, 0, 26.73))
titan.getPlanet()

# Rhea (Moon of Saturn)
rhea = Planet(color.white, 1.6, 1.6, 1.6, (130, 0, 0), load_texture('rhea.png'), unlit_shader, rotation = Vec3(0, 0, 26.73))
rhea.getPlanet()

# Iapetus (Moon of Saturn)
iapetus = Planet(color.white, 1.55, 1.55, 1.55, (130, 0, 0), load_texture('iapetus.png'), unlit_shader, rotation = Vec3(0, 0, 26.73))
iapetus.getPlanet()

# Dione (Moon of Saturn)
dione = Planet(color.white, 1.4, 1.4, 1.4, (130, 0, 0), load_texture('dione.png'), unlit_shader, rotation = Vec3(0, 0, 26.73))
dione.getPlanet()

# Tethys (Moon of Saturn)
tethys = Planet(color.white, 1.35, 1.35, 1.35, (130, 0, 0), load_texture('tethys.png'), unlit_shader, rotation = Vec3(0, 0, 26.73))
tethys.getPlanet()

# Enceladus (Moon of Saturn)
enceladus = Planet(color.white, 1.2, 1.2, 1.2, (130, 0, 0), load_texture('enceladus.png'), unlit_shader, rotation = Vec3(0, 0, 26.73))
enceladus.getPlanet()

# Mimas (Moon of Saturn)
mimas = Planet(color.white, 1.15, 1.15, 1.15, (130, 0, 0), load_texture('mimas.png'), unlit_shader, rotation = Vec3(0, 0, 26.73))
mimas.getPlanet()

# Hyperion (Moon of Saturn)
hyperion = Planet(color.white, 1, 1, 1, (130, 0, 0), load_texture('hyperion.png'), unlit_shader, rotation = Vec3(0, 0, 26.73))
hyperion.getPlanet()

# Uranus
uranus = Planet(color.white, 6, 6, 6, (140, 0, 0), load_texture('uranus.png'), unlit_shader, rotation = Vec3(0, 0, 97.77))
uranus.getPlanet()

# Uranus Trail
tr_uranus = TrailRenderer(size = (uranus.planet.scale_x, uranus.planet.scale_y), segments = 50, fade_speed = 1, parent = uranus.planet, color_gradient = [color.cyan, color.cyan.tint(-0.5), color.clear])
trail_renderers.append(tr_uranus)

# Uranus Text
uranus_text = Text(text = "Uranus", position = (0, 1, 0), parent = uranus.planet, origin = (0, 0), color = color.white, scale = 10, billboard = True)

# Ariel (Moon of Uranus)
ariel = Planet(color.white, 1.8, 1.8, 1.8, (140, 0, 0), load_texture('ariel.png'), unlit_shader, rotation = Vec3(0, 0, 97.77))
ariel.getPlanet()

# Umbriel (Moon of Uranus)
umbriel = Planet(color.white, 1.8, 1.8, 1.8, (140, 0, 0), load_texture('umbriel.png'), unlit_shader, rotation = Vec3(0, 0, 97.77))
umbriel.getPlanet()

# Titania (Moon of Uranus)
titania = Planet(color.white, 2.4, 2.4, 2.4, (140, 0, 0), load_texture('titania.png'), unlit_shader, rotation = Vec3(0, 0, 97.77))
titania.getPlanet()

# Oberon (Moon of Uranus)
oberon = Planet(color.white, 2.3, 2.3, 2.3, (140, 0, 0), load_texture('oberon.png'), unlit_shader, rotation = Vec3(0, 0, 97.77))
oberon.getPlanet()

# Neptune
neptune = Planet(color.white, 6.5, 6.5, 6.5, (160, 0, 0), load_texture('neptune.png'), unlit_shader, rotation = Vec3(0, 0, 28.32))
neptune.getPlanet()

# Neptune Trail
tr_neptune = TrailRenderer(size = (neptune.planet.scale_x, neptune.planet.scale_y), segments = 50, fade_speed = 1, parent = neptune.planet, color_gradient = [color.azure, color.azure.tint(-0.5), color.clear])
trail_renderers.append(tr_neptune)

# Neptune Text
neptune_text = Text(text = "Neptune", position = (0, 1, 0), parent = neptune.planet, origin = (0, 0), color = color.white, scale = 10, billboard = True)

# Triton (Moon of Neptune)
triton = Planet(color.white, 2.5, 2.5, 2.5, (160, 0, 0), load_texture('triton.png'), unlit_shader, rotation = Vec3(0, 0, 28.32))
triton.getPlanet()

# Nereid (Moon of Neptune)
nereid = Planet(color.white, 1, 1, 1, (160, 0, 0), load_texture('nereid.png'), unlit_shader, rotation = Vec3(0, 0, 28.32))
nereid.getPlanet()

# Proteus (Moon of Neptune)
proteus = Planet(color.white, 1.2, 1.2, 1.2, (160, 0, 0), load_texture('proteus.png'), unlit_shader, rotation = Vec3(0, 0, 28.32))
proteus.getPlanet()

# Pluto
pluto = Planet(color.white, 2, 2, 2, (180, 0, 0), load_texture('pluto.png'), unlit_shader, rotation = Vec3(0, 0, 120))
pluto.getPlanet()

# Pluto Trail
tr_pluto = TrailRenderer(size = (pluto.planet.scale_x, pluto.planet.scale_y), segments = 50, fade_speed = 1, parent = pluto.planet, color_gradient = [color.brown, color.brown.tint(-0.5), color.clear])
trail_renderers.append(tr_pluto)

# Pluto Text
pluto_text = Text(text = "Pluto", position = (0, 1, 0), parent = pluto.planet, origin = (0, 0), color = color.white, scale = 30, billboard = True)

# Charon (Moon of Pluto)
charon = Planet(color.white, 1, 1, 1, (180, 0, 0), load_texture('charon.png'),  unlit_shader, rotation = Vec3(0, 0, 0))
charon.getPlanet()

# Saturn Rings
saturn_rings = Entity(model = 'quad', texture = load_texture('saturn_rings.png'), scale = (22, 22), thickness = 10, rotation = Vec3(297, 90, 97.77), double_sided = True)

# Jupiter Rings
jupiter_rings = Entity(model = 'quad', texture = load_texture('jupiter_rings.png'), scale = (15, 15), thickness = 10, rotation = Vec3(273, 90, 97.77), double_sided = True)

# Uranus Rings
uranus_rings = Entity(model = 'quad', texture = load_texture('uranus_rings.png'), scale = (12, 12), thickness = 10, rotation = Vec3(370, 90, 97.77), double_sided = True)

# Neptune Rings
neptune_rings = Entity(model = 'quad', texture = load_texture('neptune_rings.png'), scale = (10, 10), thickness = 10, rotation = Vec3(299, 90, 97.77), double_sided = True)

# Initialize Follow Planet Variable
follow_planet = None

# Cube Grid
# Reference/Citation: https://www.ursinaengine.org/api_reference.html#Grid
cube_grid = Entity()

# Top Base
Entity(parent = cube_grid, model = Grid(20, 20), scale = 450, x = 0, y = 250, rotation = Vec3(90, 90, 0))
# Bottom Base
Entity(parent = cube_grid, model = Grid(20, 20), scale = 450, x = 0, y = -250, rotation = Vec3(90, 90, 0))

# Right Base
Entity(parent = cube_grid, model = Grid(20, 20), scale = 450, x = 250, rotation = Vec3(0, 90, 0))
# Left Base
Entity(parent = cube_grid, model = Grid(20, 20), scale = 450, x = -250, rotation = Vec3(0, 90, 0))

# Back Base
Entity(parent = cube_grid, model = Grid(20, 20), scale = 450, z = -250)
# Front Base
Entity(parent = cube_grid, model = Grid(20, 20), scale = 450, z = 250)

# Join Faces
cube_grid.combine()

# Triangle Connection
cube_grid.model.mode = 'triangle'
# Updating Model
cube_grid.model.generate()

# Cube Grid Opacity
cube_grid.color = color.rgba(255, 255, 255, 0.20)

# Reference/Citation of on_click Attribute: https://youtu.be/2V8_PaGswg4?si=OpdM5AgZQkzN_pG7
# Reference/Citation of Tooltip: https://www.ursinaengine.org/api_reference.html#Tooltip
# Reference/Citation of Planet Statistics: https://nssdc.gsfc.nasa.gov/planetary/factsheet/ 

# Moon Tooltip
tooltip_moon = Tooltip(
    '<scale:1.5><white>' + 'Moon' + '<scale:1> \n \n' +
    '''Mass: <white>0.073 x 10_24 kg<default>\n
Diameter:<white> 3475 km\n
Density:<white> 3340 kg/m_3\n
Gravity:<white> 1.6 m/s_2\n
Escape Velocity:<white> 2.4 km/s\n
Rotation Period:<white> 655.7 hours\n
Length of Day:<white> 708.7 hours\n
Perihelion:<white> 0.363* x 10^6 km\n
Aphelion:<white> 0.406* x 10^6 km\n
Orbital Period:<white> 27.3* days\n
Orbital Velocity:<white> 1.0* km/s\n
Orbital Inclination:<white> 5.1 degrees\n
Orbital Eccentricity:<white> 0.055\n
Obliquity to Orbit:<white> 6.7 degrees''',
    # Tooltip Background Color
    background_color = color.gray,
    # Tooltip Font
    font = 'VeraMono.ttf',
    # Tooltip Wordwrap
    wordwrap = 50,
)

# Sun Tooltip
tooltip_sun = Tooltip(
    '<scale:1.5><white>' + 'Sun' + '<scale:1> \n \n' +
    '''Mass: <white>2.0 x 10_30 kg<default>\n
Diameter:<white> 1,391,400 km\n
Density:<white> 1,408 kg/m_3\n
Gravity:<white> 274 m/s_2\n
Escape Velocity:<white> 617.7 km/s\n
Rotation Period:<white> 609.1 hours\n
Length of Day:<white> 9.3 hours\n
Perihelion:<white> 1.47 x 10^8 km\n
Aphelion:<white> 1.521 x 10^8 km\n
Orbital Period:<white> 365.25 days\n
Orbital Velocity:<white> 230 km/s\n
Orbital Inclination:<white> 7.25 degrees\n
Orbital Eccentricity:<white> 0.017\n
Obliquity to Orbit:<white> 23.44 degrees''',
    # Tooltip Background Color
    background_color = color.gray,
    # Tooltip Font
    font = 'VeraMono.ttf',
    # Tooltip Wordwrap
    wordwrap = 50,
)

# Mercury Tooltip
tooltip_mercury = Tooltip(
    '<scale:1.5><white>' + 'Mercury' + '<scale:1> \n \n' +
    '''Mass: <white>0.330 x 10_24 kg<default>\n
Diameter:<white> 4879 km\n
Density:<white> 5429 kg/m_3\n
Gravity:<white> 3.7 m/s_2\n
Escape Velocity:<white> 4.3 km/s\n
Rotation Period:<white> 1407.6 hours\n
Length of Day:<white> 4222.6 hours\n
Perihelion:<white> 46.0 x 10^6 km\n
Aphelion:<white> 69.8 x 10^6 km\n
Orbital Period:<white> 88.0 days\n
Orbital Velocity:<white> 47.4 km/s\n
Orbital Inclination:<white> 7.0 degrees\n
Orbital Eccentricity:<white> 0.206\n
Obliquity to Orbit:<white> 0.034 degrees''',
    # Tooltip Background Color
    background_color = color.gray,
    # Tooltip Font
    font = 'VeraMono.ttf',
    # Tooltip Wordwrap
    wordwrap = 50,
)

# Venus Tooltip
tooltip_venus = Tooltip(
    '<scale:1.5><white>' + 'Venus' + '<scale:1> \n \n' +
    '''Mass: <white>4.87 x 10_24 kg<default>\n
Diameter:<white> 12,104 km\n
Density:<white> 5243 kg/m_3\n
Gravity:<white> 8.9 m/s_2\n
Escape Velocity:<white> 10.4 km/s\n
Rotation Period:<white> -5832.5 hours\n
Length of Day:<white> 2802.0 hours\n
Perihelion:<white> 107.5 x 10^6 km\n
Aphelion:<white> 108.9 x 10^6 km\n
Orbital Period:<white> 224.7 days\n
Orbital Velocity:<white> 35.0 km/s\n
Orbital Inclination:<white> 3.4 degrees\n
Orbital Eccentricity:<white> 0.007\n
Obliquity to Orbit:<white> 177.4 degrees''',
    # Tooltip Background Color
    background_color = color.gray,
    # Tooltip Font
    font = 'VeraMono.ttf',
    # Tooltip Wordwrap
    wordwrap = 50,
)

# Earth Tooltip
tooltip_earth = Tooltip(
    '<scale:1.5><white>' + 'Earth' + '<scale:1> \n \n' +
    '''Mass: <white>5.97 x 10_24 kg<default>\n
Diameter:<white> 12,756 km\n
Density:<white> 5514 kg/m_3\n
Gravity:<white> 9.8 m/s_2\n
Escape Velocity:<white> 11.2 km/s\n
Rotation Period:<white> 23.9 hours\n
Length of Day:<white> 24.0 hours\n
Perihelion:<white> 147.1 x 10^6 km\n
Aphelion:<white> 152.1 x 10^6 km\n
Orbital Period:<white> 365.2 days\n
Orbital Velocity:<white> 29.8 km/s\n
Orbital Inclination:<white> 0.0 degrees\n
Orbital Eccentricity:<white> 0.017\n
Obliquity to Orbit:<white> 23.4 degrees''',
    # Tooltip Background Color
    background_color = color.gray,
    # Tooltip Font
    font = 'VeraMono.ttf',
    # Tooltip Wordwrap
    wordwrap = 50,
)

# Mars Tooltip
tooltip_mars = Tooltip(
    '<scale:1.5><white>' + 'Mars' + '<scale:1> \n \n' +
    '''Mass: <white>0.642 x 10_24 kg<default>\n
Diameter:<white> 6792 km\n
Density:<white> 3934 kg/m_3\n
Gravity:<white> 3.7 m/s_2\n
Escape Velocity:<white> 5.0 km/s\n
Rotation Period:<white> 24.6 hours\n
Length of Day:<white> 24.7 hours\n
Perihelion:<white> 206.7 x 10^6 km\n
Aphelion:<white> 249.3 x 10^6 km\n
Orbital Period:<white> 687.0 days\n
Orbital Velocity:<white> 24.1 km/s\n
Orbital Inclination:<white> 1.8 degrees\n
Orbital Eccentricity:<white> 0.094\n
Obliquity to Orbit:<white> 25.2 degrees''',
    # Tooltip Background Color
    background_color = color.gray,
    # Tooltip Font
    font = 'VeraMono.ttf',
    # Tooltip Wordwrap
    wordwrap = 50,
)

# Jupiter Tooltip
tooltip_jupiter = Tooltip(
    '<scale:1.5><white>' + 'Jupiter' + '<scale:1> \n \n' +
    '''Mass: <white>1898 x 10_24 kg<default>\n
Diameter:<white> 142,984 km\n
Density:<white> 1326 kg/m_3\n
Gravity:<white> 23.1 m/s_2\n
Escape Velocity:<white> 59.5 km/s\n
Rotation Period:<white> 9.9 hours\n
Length of Day:<white> 9.9 hours\n
Perihelion:<white> 740.6 x 10^6 km\n
Aphelion:<white> 816.4 x 10^6 km\n
Orbital Period:<white> 4331 days\n
Orbital Velocity:<white> 13.1 km/s\n
Orbital Inclination:<white> 1.3 degrees\n
Orbital Eccentricity:<white> 0.049\n
Obliquity to Orbit:<white> 3.1 degrees''',
    # Tooltip Background Color
    background_color = color.gray,
    # Tooltip Font
    font = 'VeraMono.ttf',
    # Tooltip Wordwrap
    wordwrap = 50,
)

# Saturn Tooltip
tooltip_saturn = Tooltip(
    '<scale:1.5><white>' + 'Saturn' + '<scale:1> \n \n' +
    '''Mass: <white>568 x 10_24 kg<default>\n
Diameter:<white> 120,536 km\n
Density:<white> 687 kg/m_3\n
Gravity:<white> 9.0 m/s_2\n
Escape Velocity:<white> 35.5 km/s\n
Rotation Period:<white> 10.7 hours\n
Length of Day:<white> 10.7 hours\n
Perihelion:<white> 1357.6 x 10^6 km\n
Aphelion:<white> 1506.5 x 10^6 km\n
Orbital Period:<white> 10,747 days\n
Orbital Velocity:<white> 9.7 km/s\n
Orbital Inclination:<white> 2.5 degrees\n
Orbital Eccentricity:<white> 0.052\n
Obliquity to Orbit:<white> 26.7 degrees''',
    # Tooltip Background Color
    background_color = color.gray,
    # Tooltip Font
    font = 'VeraMono.ttf',
    # Tooltip Wordwrap
    wordwrap = 50,
)

# Uranus Tooltip
tooltip_uranus = Tooltip(
    '<scale:1.5><white>' + 'Uranus' + '<scale:1> \n \n' +
    '''Mass: <white>86.8 x 10_24 kg<default>\n
Diameter:<white> 51,118 km\n
Density:<white> 1270 kg/m_3\n
Gravity:<white> 8.7 m/s_2\n
Escape Velocity:<white> 21.3 km/s\n
Rotation Period:<white> -17.2 hours\n
Length of Day:<white> 17.2 hours\n
Perihelion:<white> 2732.7 x 10^6 km\n
Aphelion:<white> 3001.4 x 10^6 km\n
Orbital Period:<white> 30,589 days\n
Orbital Velocity:<white> 6.8 km/s\n
Orbital Inclination:<white> 0.8 degrees\n
Orbital Eccentricity:<white> 0.047\n
Obliquity to Orbit:<white> 97.8 degrees''',
    # Tooltip Background Color
    background_color = color.gray,
    # Tooltip Font
    font = 'VeraMono.ttf',
    # Tooltip Wordwrap
    wordwrap = 50,
)

# Neptune Tooltip
tooltip_neptune = Tooltip(
    '<scale:1.5><white>' + 'Neptune' + '<scale:1> \n \n' +
    '''Mass: <white>102 x 10_24 kg<default>\n
Diameter:<white> 49,528 km\n
Density:<white> 1638 kg/m_3\n
Gravity:<white> 11.0 m/s_2\n
Escape Velocity:<white> 23.5 km/s\n
Rotation Period:<white> 16.1 hours\n
Length of Day:<white> 16.1 hours\n
Perihelion:<white> 4471.1 x 10^6 km\n
Aphelion:<white> 4558.9 x 10^6 km\n
Orbital Period:<white> 59,800 days\n
Orbital Velocity:<white> 5.4 km/s\n
Orbital Inclination:<white> 1.8 degrees\n
Orbital Eccentricity:<white> 0.010\n
Obliquity to Orbit:<white> 28.3 degrees''',
    # Tooltip Background Color
    background_color = color.gray,
    # Tooltip Font
    font = 'VeraMono.ttf',
    # Tooltip Wordwrap
    wordwrap = 50,
)

# Pluto Tooltip
tooltip_pluto = Tooltip(
    '<scale:1.5><white>' + 'Pluto' + '<scale:1> \n \n' +
    '''Mass: <white>0.0130 x 10_24 kg<default>\n
Diameter:<white> 2376 km\n
Density:<white> 1850 kg/m_3\n
Gravity:<white> 0.6 m/s_2\n
Escape Velocity:<white> 1.2 km/s\n
Rotation Period:<white> -153.3 hours\n
Length of Day:<white> 153.3 hours\n
Perihelion:<white> 4436.8 x 10^6 km\n
Aphelion:<white> 7375.9 x 10^6 km\n
Orbital Period:<white> 90,560 days\n
Orbital Velocity:<white> 4.7 km/s\n
Orbital Inclination:<white> 17.2 degrees\n
Orbital Eccentricity:<white> 0.244\n
Obliquity to Orbit:<white> 119.5 degrees''',
    # Tooltip Background Color
    background_color = color.gray,
    # Tooltip Font
    font = 'VeraMono.ttf',
    # Tooltip Wordwrap
    wordwrap = 50,
)

# Enable Sun Tooltip
def tooltip_sun_enter():
    tooltip_sun.enabled = True

# Disable Sun Tooltip
def tooltip_sun_exit():
    tooltip_sun.enabled = False

# Sun Tooltip Function Listener
sun.planet.on_mouse_enter = tooltip_sun_enter
sun.planet.on_mouse_exit = tooltip_sun_exit

# Enable Mercury Tooltip
def tooltip_mercury_enter():
    tooltip_mercury.enabled = True

# Disable Mercury Tooltip
def tooltip_mercury_exit():
    tooltip_mercury.enabled = False

# Mercury Tooltip Function Listener
mercury.planet.on_mouse_enter = tooltip_mercury_enter
mercury.planet.on_mouse_exit = tooltip_mercury_exit

# Enable Venus Tooltip
def tooltip_venus_enter():
    tooltip_venus.enabled = True

# Disable Venus Tooltip
def tooltip_venus_exit():
    tooltip_venus.enabled = False

# Venus Tooltip Function Listener
venus.planet.on_mouse_enter = tooltip_venus_enter
venus.planet.on_mouse_exit = tooltip_venus_exit

# Enable Earth Tooltip
def tooltip_earth_enter():
    tooltip_earth.enabled = True

# Disable Earth Tooltip
def tooltip_earth_exit():
    tooltip_earth.enabled = False

# Earth Tooltip Function Listener
earth.planet.on_mouse_enter = tooltip_earth_enter
earth.planet.on_mouse_exit = tooltip_earth_exit

# Enable Mars Tooltip
def tooltip_mars_enter():
    tooltip_mars.enabled = True

# Disable Mars Tooltip
def tooltip_mars_exit():
    tooltip_mars.enabled = False

# Mars Tooltip Function Listener
mars.planet.on_mouse_enter = tooltip_mars_enter
mars.planet.on_mouse_exit = tooltip_mars_exit

# Enable Jupiter Tooltip
def tooltip_jupiter_enter():
    tooltip_jupiter.enabled = True

# Disable Jupiter Tooltip
def tooltip_jupiter_exit():
    tooltip_jupiter.enabled = False

# Jupiter Tooltip Function Listener
jupiter.planet.on_mouse_enter = tooltip_jupiter_enter
jupiter.planet.on_mouse_exit = tooltip_jupiter_exit

# Enable Saturn Tooltip
def tooltip_saturn_enter():
    tooltip_saturn.enabled = True

# Disable Saturn Tooltip
def tooltip_saturn_exit():
    tooltip_saturn.enabled = False

# Saturn Tooltip Function Listener
saturn.planet.on_mouse_enter = tooltip_saturn_enter
saturn.planet.on_mouse_exit = tooltip_saturn_exit

# Enable Uranus Tooltip
def tooltip_uranus_enter():
    tooltip_uranus.enabled = True

# Disable Uranus Tooltip
def tooltip_uranus_exit():
    tooltip_uranus.enabled = False

# Saturn Uranus Function Listener
uranus.planet.on_mouse_enter = tooltip_uranus_enter
uranus.planet.on_mouse_exit = tooltip_uranus_exit

# Enable Neptune Tooltip
def tooltip_neptune_enter():
    tooltip_neptune.enabled = True

# Disable Neptune Tooltip
def tooltip_neptune_exit():
    tooltip_neptune.enabled = False

# Neptune Uranus Function Listener
neptune.planet.on_mouse_enter = tooltip_neptune_enter
neptune.planet.on_mouse_exit = tooltip_neptune_exit

# Enable Pluto Tooltip
def tooltip_pluto_enter():
    tooltip_pluto.enabled = True

# Disable Pluto Tooltip
def tooltip_pluto_exit():
    tooltip_pluto.enabled = False

# Pluto Uranus Function Listener
pluto.planet.on_mouse_enter = tooltip_pluto_enter
pluto.planet.on_mouse_exit = tooltip_pluto_exit

# Light Mode Button
light_mode = Button(scale = 0.05, color = color.white, x = -0.63, y = -0.45, text = 'L', text_color = color.black)
# Dark Mode Button
dark_mode = Button(scale = 0.05, color = color.gray, x = -0.63, y = -0.38, text = 'D', text_color = color.white)

# Light Mode Function
def light():
    # White Window Color
    window.color = color.white
    # Window FPS Counter Color
    window.fps_counter.color = color.black
    # Slider Knob Color
    slider.knob.color = color.black
    # Change Cube Grid Color & Opacity
    cube_grid.color = color.rgba(0, 0, 0, 0.20)
    # Sun Text Black Color
    sun_text.color = color.black
    # Mercury Text Black Color
    mercury_text.color = color.black
    # Venus Text Black Color
    venus_text.color = color.black
    # Earth Text Black Color
    earth_text.color = color.black
    # Mars Text Black Color
    mars_text.color = color.black
    # Jupiter Text Black Color
    jupiter_text.color = color.black
    # Saturn Text Black Color
    saturn_text.color = color.black
    # Uranus Text Black Color
    uranus_text.color = color.black
    # Neptune Text Black Color
    neptune_text.color = color.black
    # Pluto Text Black Colord
    pluto_text.color = color.black
    # Cog Button Black Color
    window.cog_button.color = color.black

# Dark Mode Function
def dark():
    # Black Window Color
    window.color = color.black
    # Window FPS Counter Color
    window.fps_counter.color = color.white
    # Slider Knob Color
    slider.knob.color = color.gray
    # Change Cube Grid Color & Opacity
    cube_grid.color = color.rgba(255, 255, 255, 0.20)
    # Sun Text White Color
    sun_text.color = color.white
    # Mercury Text White Color
    mercury_text.color = color.white
    # Venus Text White Color
    venus_text.color = color.white
    # Earth Text White Color
    earth_text.color = color.white
    # Mars Text White Color
    mars_text.color = color.white
    # Jupiter Text White Color
    jupiter_text.color = color.white
    # Saturn Text White Color
    saturn_text.color = color.white
    # Uranus Text White Color
    uranus_text.color = color.white
    # Neptune Text White Color
    neptune_text.color = color.white
    # Pluto Text White White
    pluto_text.color = color.white
    # Cog Button White Color
    window.cog_button.color = color.white

# Light Mode Function Listener
light_mode.on_click = light
# Dark Mode Function Listener
dark_mode.on_click = dark

# Update Function
def update():
    # Time Variable
    global t
    # Increment Time
    t += 0.01
    
    # Relative Sun
    sun.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = sun.planet)
    
    # Rotation Radius Moon
    radius_moon = 8
    # Relative Moon 
    moon.planet.rotate(Vec3(0, 0, 6.68) * -2, relative_to = moon.planet)
    # Rotate Moon X
    moon.planet.x = math.cos(t / 0.0748) * radius_moon + earth.planet.x
    # Rotate Moon Z
    moon.planet.z = math.sin(t / 0.0748) * radius_moon + earth.planet.z
    
    # Relative Jupiter Rings
    jupiter_rings.rotate(Vec3(0, 0, 1) * 2, relative_to = jupiter_rings)
    # Rotate Jupiter Rings X
    jupiter_rings.x = jupiter.planet.x
    # Rotate Jupiter Rings Z 
    jupiter_rings.z = jupiter.planet.z
    
    # Relative Uranus Rings
    uranus_rings.rotate(Vec3(0, 0, 1) * -2, relative_to = uranus_rings)
    # Rotate Uranus Rings X
    uranus_rings.x = uranus.planet.x
    # Rotate Uranus Rings Z
    uranus_rings.z = uranus.planet.z
    
    # Relative Neptune Rings
    neptune_rings.rotate(Vec3(0, 0, 1) * 2, relative_to = neptune_rings)
    # Rotate Neptune Rings X
    neptune_rings.x = neptune.planet.x
    # Rotate Neptune Rings Z
    neptune_rings.z = neptune.planet.z
        
    # Rotation Radius Mercury
    radius_mercury = 25
    # Rotate Mercury X
    mercury.planet.x = math.cos(t / 0.24) * radius_mercury
    # Rotate Mercury Z
    mercury.planet.z = math.sin(t / 0.24) * radius_mercury
    # Relative Mercury
    mercury.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = mercury.planet)
    
    # Rotation Radius Venus
    radius_venus = 45
    # Rotate Venus X
    venus.planet.x = math.cos(t / 0.62) * radius_venus
    # Rotate Venus Z
    venus.planet.z = math.sin(t / 0.62) * radius_venus
    # Relative Venus
    venus.planet.rotate(Vec3(0, 1, 0) * 2, relative_to = venus.planet)
    
    # Rotation Radius Earth 
    radius_earth = 65
    # Rotate Venus X
    earth.planet.x = math.cos(t) * radius_earth
    # Rotate Venus Z
    earth.planet.z = math.sin(t) * radius_earth
    # Relative Earth
    earth.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = earth.planet)
      
    # Rotation Radius Mars
    radius_mars = 85
    # Rotate Mars X
    mars.planet.x = math.cos(t / 1.88) * radius_mars
    # Rotate Mars Z
    mars.planet.z = math.sin(t / 1.88) * radius_mars
    # Relative Mars
    mars.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = mars.planet)
    
     # Rotation Radius Phobos
    radius_phobos = 5
    # Rotate Phobos X
    phobos.planet.x = math.cos(t / 0.087) * radius_phobos + mars.planet.x
    # Rotate Phobos Z
    phobos.planet.z = math.sin(t / 0.087) * radius_phobos + mars.planet.z
    # Relative Phobos
    phobos.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = phobos.planet)
    
     # Rotation Radius Deimos
    radius_deimos = 8
    # Rotate Deimos X
    deimos.planet.x = math.cos(t / 0.346) * radius_deimos + mars.planet.x
    # Rotate Deimos Z
    deimos.planet.z = math.sin(t / 0.346) * radius_deimos + mars.planet.z
    # Relative Deimos
    deimos.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = deimos.planet)
    
    # Rotation Radius Jupiter
    radius_jupiter = 110
    # Rotate Jupiter X
    jupiter.planet.x = math.cos(t / 11.86) * radius_jupiter
    # Rotate Jupiter Z
    jupiter.planet.z = math.sin(t / 11.86) * radius_jupiter
    # Relative Jupiter
    jupiter.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = jupiter.planet)
    
    # Rotation Radius Amalthea
    radius_amalthea = 7
    # Rotate Amalthea X
    amalthea.planet.x = math.cos(t / 0.498) * radius_amalthea + jupiter.planet.x
    # Rotate Amalthea Z
    amalthea.planet.z = math.sin(t / 0.498) * radius_amalthea + jupiter.planet.z
    # Relative Amalthea
    amalthea.planet.rotate(Vec3(0, 1, 0) * -2, relative_to=jupiter.planet)

    # Rotation Radius Io
    radius_io = 10
    # Rotate Io X
    io.planet.x = math.cos(t / 1.769) * radius_io + jupiter.planet.x
    # Rotate Io Z
    io.planet.z = math.sin(t / 1.769) * radius_io + jupiter.planet.z
    # Relative Io
    io.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = jupiter.planet)

    # Rotation Radius Europa
    radius_europa = 14
    # Rotate Europa X
    europa.planet.x = math.cos(t / 3.551) * radius_europa + jupiter.planet.x
    # Rotate Europa Z
    europa.planet.z = math.sin(t / 3.551) * radius_europa + jupiter.planet.z
    # Relative Europa
    europa.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = jupiter.planet)

    # Rotation Radius Ganymede
    radius_ganymede = 18
    # Rotate Ganymede X
    ganymede.planet.x = math.cos(t / 7.155) * radius_ganymede + jupiter.planet.x
    # Rotate Ganymede Z
    ganymede.planet.z = math.sin(t / 7.155) * radius_ganymede + jupiter.planet.z
    # Relative Ganymede
    ganymede.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = jupiter.planet)

    # Rotation Radius Callisto
    radius_callisto = 23
    # Rotate Callisto X
    callisto.planet.x = math.cos(t / 16.689) * radius_callisto + jupiter.planet.x
    # Rotate Callisto Z
    callisto.planet.z = math.sin(t / 16.689) * radius_callisto + jupiter.planet.z
    # Relative Callisto
    callisto.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = jupiter.planet)

    # Rotation Radius Himalia
    radius_himalia = 35
    # Rotate Himalia X
    himalia.planet.x = math.cos(t / 250.566) * radius_himalia + jupiter.planet.x
    # Rotate Himalia Z
    himalia.planet.z = math.sin(t / 250.566) * radius_himalia + jupiter.planet.z
    # Relative Himalia
    himalia.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = jupiter.planet)

    # Rotation Radius Saturn
    radius_saturn = 135
    # Rotate Saturn X
    saturn.planet.x = math.cos(t / 29.46) * radius_saturn
    # Rotate Saturn Z
    saturn.planet.z = math.sin(t / 29.46) * radius_saturn
    # Relative Saturn
    saturn.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = saturn.planet)

    # Relative Saturn Rings
    saturn_rings.rotate(Vec3(0, 0, 1) * 2, relative_to = saturn_rings)
    # Rotate Saturn Rings X
    saturn_rings.x = saturn.planet.x
    # Rotate Saturn Rings Z
    saturn_rings.z = saturn.planet.z
    
    # Rotation Radius Mimas
    radius_mimas = 8
    # Rotate Mimas X
    mimas.planet.x = math.cos(t / 0.94) * radius_mimas + saturn.planet.x
    # Rotate Mimas Z
    mimas.planet.z = math.sin(t / 0.94) * radius_mimas + saturn.planet.z
    # Relative Mimas
    mimas.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = saturn.planet)

    # Rotation Radius Enceladus
    radius_enceladus = 11
    # Rotate Enceladus X
    enceladus.planet.x = math.cos(t / 1.37) * radius_enceladus + saturn.planet.x
    # Rotate Enceladus Z
    enceladus.planet.z = math.sin(t / 1.37) * radius_enceladus + saturn.planet.z
    # Relative Enceladus
    enceladus.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = saturn.planet)

    # Rotation Radius Tethys
    radius_tethys = 14
    # Rotate Tethys X
    tethys.planet.x = math.cos(t / 1.89) * radius_tethys + saturn.planet.x
    # Rotate Tethys Z
    tethys.planet.z = math.sin(t / 1.89) * radius_tethys + saturn.planet.z
    # Relative Tethys
    tethys.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = saturn.planet)

    # Rotation Radius Dione
    radius_dione = 17
    # Rotate Dione X
    dione.planet.x = math.cos(t / 2.74) * radius_dione + saturn.planet.x
    # Rotate Dione Z
    dione.planet.z = math.sin(t / 2.74) * radius_dione + saturn.planet.z
    # Relative Dione
    dione.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = saturn.planet)

    # Rotation Radius Rhea
    radius_rhea = 21
    # Rotate Rhea X
    rhea.planet.x = math.cos(t / 4.52) * radius_rhea + saturn.planet.x
    # Rotate Rhea Z
    rhea.planet.z = math.sin(t / 4.52) * radius_rhea + saturn.planet.z
    # Relative Rhea
    rhea.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = saturn.planet)

    # Rotation Radius Titan
    radius_titan = 26
    # Rotate Titan X
    titan.planet.x = math.cos(t / 15.95) * radius_titan + saturn.planet.x
    # Rotate Titan Z
    titan.planet.z = math.sin(t / 15.95) * radius_titan + saturn.planet.z
    # Relative Titan
    titan.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = saturn.planet)

    # Rotation Radius Hyperion
    radius_hyperion = 32
    # Rotate Hyperion X
    hyperion.planet.x = math.cos(t / 21.28) * radius_hyperion + saturn.planet.x
    # Rotate Hyperion Z
    hyperion.planet.z = math.sin(t / 21.28) * radius_hyperion + saturn.planet.z
    # Relative Hyperion
    hyperion.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = saturn.planet)

    # Rotation Radius Iapetus
    radius_iapetus = 40
    # Rotate Iapetus X
    iapetus.planet.x = math.cos(t / 79.33) * radius_iapetus + saturn.planet.x
    # Rotate Iapetus Z
    iapetus.planet.z = math.sin(t / 79.33) * radius_iapetus + saturn.planet.z
    # Relative Iapetus
    iapetus.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = saturn.planet)

    # Rotation Radius Uranus
    radius_uranus = 160
    # Rotate Uranus X
    uranus.planet.x = math.cos(t / 84.01) * radius_uranus
    # Rotate Uranus Z
    uranus.planet.z = math.sin(t / 84.01) * radius_uranus
    # Relative Uranus
    uranus.planet.rotate(Vec3(0, 1, 0) * 2, relative_to = uranus.planet)
    
    # Rotation Radius Ariel
    radius_ariel = 8
    # Rotate Ariel X
    ariel.planet.x = math.cos(t / 2.520379) * radius_ariel + uranus.planet.x
    # Rotate Ariel Z
    ariel.planet.z = math.sin(t / 2.520379) * radius_ariel + uranus.planet.z
    # Relative Ariel
    ariel.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = uranus.planet)

    # Rotation Radius Umbriel
    radius_umbriel = 12
    # Rotate Umbriel X
    umbriel.planet.x = math.cos(t / 4.144176) * radius_umbriel + uranus.planet.x
    # Rotate Umbriel Z
    umbriel.planet.z = math.sin(t / 4.144176) * radius_umbriel + uranus.planet.z
    # Relative Umbriel
    umbriel.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = uranus.planet)

    # Rotation Radius Titania
    radius_titania = 17
    # Rotate Titania X
    titania.planet.x = math.cos(t / 8.705867) * radius_titania + uranus.planet.x
    # Rotate Titania Z
    titania.planet.z = math.sin(t / 8.705867) * radius_titania + uranus.planet.z
    # Relative Titania
    titania.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = uranus.planet)

    # Rotation Radius Oberon
    radius_oberon = 22
    # Rotate Oberon X
    oberon.planet.x = math.cos(t / 13.463234) * radius_oberon + uranus.planet.x
    # Rotate Oberon Z
    oberon.planet.z = math.sin(t / 13.463234) * radius_oberon + uranus.planet.z
    # Relative Oberon
    oberon.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = uranus.planet)
    
    # Rotation Radius Neptune
    radius_neptune = 185
    # Rotate Neptune X
    neptune.planet.x = math.cos(t / 164.8) * radius_neptune
    # Rotate Neptune Z
    neptune.planet.z = math.sin(t / 164.8) * radius_neptune
    # Relative Neptune
    neptune.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = neptune.planet)
    
    # Rotation Radius Proteus
    radius_proteus = 8
    # Rotate Proteus X
    proteus.planet.x = math.cos(t / 1.122315) * radius_proteus + neptune.planet.x
    # Rotate Proteus Z
    proteus.planet.z = math.sin(t / 1.122315) * radius_proteus + neptune.planet.z
    # Relative Proteus
    proteus.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = neptune.planet)

    # Rotation Radius Triton
    radius_triton = 14
    # Rotate Triton X
    triton.planet.x = math.cos(t / -5.876854) * radius_triton + neptune.planet.x
    # Rotate Triton Z
    triton.planet.z = math.sin(t / -5.876854) * radius_triton + neptune.planet.z
    # Relative Triton
    triton.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = neptune.planet)

    # Rotation Radius Nereid
    radius_nereid = 35
    # Rotate Nereid X
    nereid.planet.x = math.cos(t / 360.13619) * radius_nereid - 26.3 + neptune.planet.x
    # Rotate Nereid Z
    nereid.planet.z = math.sin(t / 360.13619) * 23.1 + neptune.planet.z
    # Relative Nereid
    nereid.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = neptune.planet)
    
    # Rotation Radius Pluto
    radius_pluto = 210
    # Rotate Pluto X
    pluto.planet.x = math.cos(t / 248.0) * radius_pluto
    # Rotate Pluto Z
    pluto.planet.z = math.sin(t / 248.0) * radius_pluto
    # Relative Pluto
    pluto.planet.rotate(Vec3(0, 1, 0) * 2, relative_to = pluto.planet)

     # Rotation Radius Charon
    radius_charon = 5
    # Rotate Charon X
    charon.planet.x = math.cos(t / 6.387) * radius_charon + pluto.planet.x
    # Rotate Charon Z
    charon.planet.z = math.sin(t / 6.387) * radius_charon + pluto.planet.z
    # Relative Charon
    charon.planet.rotate(Vec3(0, 1, 0) * -2, relative_to = pluto.planet)
    
    # Reference/Citation: https://www.ursinaengine.org/api_reference.html#camera
    # Enables Follow Planet Feature
    if follow_planet != None:
        # Update Camera Position Based on Planet Position
        camera.position = follow_planet.planet.position + Vec3(5, 8, -15)
        # Position Camera Towards Planet
        camera.look_at(follow_planet.planet.position)
            
# Reference/Citation: https://stackoverflow.com/questions/68065745/left-click-detection-with-ursina, https://www.ursinaengine.org/faq.html  
# Keyboard Movement 
    # Conditional 'd' Key
    if (held_keys['d']):
        # 1.0 Move Right
        camera.position += Vec3(1.0, 0, 0)
    # Conditional 'w' Key
    elif (held_keys['w']):
        # 1.0 Move Forward
        camera.position += Vec3(0, 0, 1.0)
    # Conditional 's' Key
    elif (held_keys['s']):
        # 1.0 Move Backward
        camera.position += Vec3(0, 0, -1.0)
    # Conditional 'a' Key
    elif (held_keys['a']):
        # 1.0 Move Left
        camera.position += Vec3(-1.0, 0, 0) 

    # Conditional 'e' Key
    elif (held_keys['e']):
        # 1.0 Move Up
        camera.position += Vec3(0, 1.0, 0)
    # Conditional 'q' Key
    elif (held_keys['q']):
        # 1.0 Move Down
        camera.position += Vec3(0, -1.0, 0)
          
    # Conditional 'r' Key 
    elif (held_keys['r']):
        # Origin Position
        camera.position = Vec3(0, 0, 0)
        # Origin Rotation
        camera.rotation = Vec3(0, 0, 0)

    # Conditional 'up arrow' Key 
    elif (held_keys['up arrow']):
        # 1.0 Rotate Up
        camera.rotation += Vec3(1.0, 0, 0)
    # Conditional 'down arrow' Key 
    elif (held_keys['down arrow']):
        # 1.0 Rotate Down
        camera.rotation += Vec3(-1.0, 0, 0)
    # Conditional 'left arrow' Key 
    elif (held_keys['left arrow']):
        # 1.0 Rotate Left
        camera.rotation += Vec3(0, 1.0, 0)
    # Conditional 'right arrow' Key 
    elif (held_keys['right arrow']):
        # 1.0 Rotate Right
        camera.rotation += Vec3(0, -1.0, 0)

    # Conditional 'mouse' Key
    elif (mouse.moving == True):
        # Reference/Citation: https://www.ursinaengine.org/api_reference.html#mouse
        # Delta Mouse Movement 
        camera.rotation += Vec3(mouse.delta.y * 5, mouse.delta.x * 5, 0)

    # Print Camera Rotation Coordinates
    print(camera.rotation)
    # Print Camera Position Coordinates
    print(camera.position)

# Reference/Citation: https://www.ursinaengine.org/api_reference.html#input_handler
# Input Function
def input(key):
    # Declared Follow Planet Global Variable
    global follow_planet
    
    # Conditional 'left mouse down' Key
    if key == 'left mouse down':
        # Disable EditorCamera
        EditorCamera(enabled = False)
        # Hovering Earth
        if mouse.hovered_entity == earth.planet:
            follow_planet = earth
        # Hovering Mercury
        elif mouse.hovered_entity == mercury.planet:
            follow_planet = mercury
        # Hovering Venus
        elif mouse.hovered_entity == venus.planet:
            follow_planet = venus
        # Hovering Mars
        elif mouse.hovered_entity == mars.planet:
            follow_planet = mars
        # Hovering Jupiter
        elif mouse.hovered_entity == jupiter.planet:
            follow_planet = jupiter
        # Hovering Saturn
        elif mouse.hovered_entity == saturn.planet:
            follow_planet = saturn
        # Hovering Uranus
        elif mouse.hovered_entity == uranus.planet:
            follow_planet = uranus
        # Hovering Neptune
        elif mouse.hovered_entity == neptune.planet:
            follow_planet = neptune
        # Hovering Pluto
        elif mouse.hovered_entity == pluto.planet:
            follow_planet = pluto

    # Conditional 'i' Key 
    if key == 'i':
        # Unfollow Planet
        follow_planet = None
        
    # Conditional 'escape' Key
    if key == 'escape':
        # Iterate in Trail Renderer List
        for e in trail_renderers:
            # Disable Trails
            e.enabled = not e.enabled
    # Conditional 'f' Key
    elif key == 'f':
        # Mute Audio
        a.pause()
    # Conditional 'o' Key
    elif key == 'o':
        # Resume Audio
        a.resume()

# Call Update Function 
update()

# Reference/Citation: https://www.ursinaengine.org/api_reference.html#EditorCamera
# Camera
camera = EditorCamera()

# Launch Application
app.run()
