"""Layer 2 features removed from the ALD etch field, in micrometres."""
import gdsfactory as gf

ALD = (2, 0)


def ald_pattern(dimensions, marker_length=20, groups=4, pitch=14000 / 9):
    """One half-edge, centred on x=0, extending inward from y=0."""
    shapes = [gf.components.rectangle(size=size, layer=ALD) for size in dimensions]
    return repeat_group(shapes, marker_length, groups, pitch)


def repeat_group(shapes, marker_length=20, groups=4, pitch=14000 / 9):
    """Repeat Layer 2 shapes with lower edges on y=0 and centres 250 um apart."""
    features = gf.Component()
    ticks = gf.Component()
    # Keep the original group geometry and centre the train in its half.
    for group in range(groups):
        x = (group - (groups - 1) / 2) * pitch - 875
        for i, shape in enumerate(shapes, start=1):
            ref = features.add_ref(shape)
            ref.dx = x + i * 250
            ref.dymin = 0

        marker = gf.components.rectangle(size=(200, marker_length), layer=ALD)
        features.add_ref(marker).movex(x + 1300)
        for j in range(group + 1):
            tick = gf.components.rectangle(size=(10, 5), layer=ALD)
            ticks.add_ref(tick).move((x + 1300 + (j + 1) * 20, marker_length - 5))

    return gf.boolean(A=features, B=ticks, operation="not", layer=ALD)
