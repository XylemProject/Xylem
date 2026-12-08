# xylem:job xylem:math.degrees
# xylem:function degrees_pl

sub degrees_pl {
    my ($r) = @_;
    return $r * (180.0 / 3.141592653589793);
}
