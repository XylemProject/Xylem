# xylem:job xylem:math.cos_deg
# xylem:function cos_deg_pl

sub cos_deg_pl {
    my ($d) = @_;
    return cos($d * (3.141592653589793 / 180.0));
}
