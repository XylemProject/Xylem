# xylem:job xylem:math.sin_deg
# xylem:function sin_deg_pl

sub sin_deg_pl {
    my ($d) = @_;
    return sin($d * (3.141592653589793 / 180.0));
}
