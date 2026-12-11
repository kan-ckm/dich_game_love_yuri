transform button_fadeinout:
    alpha 0.0
    on hover:
        linear 0.2 alpha 1.0
    on idle:
        linear 0.2 alpha 0.0

transform saveslot_tint:
    on hover:
        linear 0.2 matrixcolor BrightnessMatrix(0.05)
    on idle:
        linear 0.2 matrixcolor BrightnessMatrix(0.0)