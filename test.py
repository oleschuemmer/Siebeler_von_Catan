import miniworlds

world = miniworlds.World(400, 300)
greeting = miniworlds.Text((20, 20), "Press n to enter your name.")#

toolbar = Toolbar()
toolbar.add(Button("Restart"))
world.camera.add_right(toolbar)

world.run()