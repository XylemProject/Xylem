// xylem:job xylem:render.lerp_color_rgb
// xylem:function lerp_color_rgb_cpp
// xylem:signature Rgb(double, double, double, double, double, double, double)

struct Rgb { double r; double g; double b; };

extern "C" Rgb lerp_color_rgb_cpp(double r1, double g1, double b1, double r2, double g2, double b2, double t) {
    return Rgb{r1 + (r2 - r1) * t, g1 + (g2 - g1) * t, b1 + (b2 - b1) * t};
}
