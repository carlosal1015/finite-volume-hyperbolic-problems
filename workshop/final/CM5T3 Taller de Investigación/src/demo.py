#!/usr/bin/env python

from clawpack.pyclaw.examples import (
    advection_1d,
    acoustics_1d,
    variable_coefficient_advection,
    burgers_1d,
    woodward_colella_blast,
    shocktube,
    stegoton,
    traffic,
)

model = advection_1d.setup()
model.run()
model.plot()

from clawpack.visclaw import animation_tools

animation_tools.make_anim_outputs_from_plotdir(
    plotdir=model.plotdir, anim_name="advection_animation"
)
# claw = shock_bubble_interaction.setup()
# claw.run()
# claw.plot()
